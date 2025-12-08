import subprocess
import shutil
import os
import json
import re
import time
import sys
import argparse


title = """
           _         _     _  __ _   
          | |       | |   (_)/ _| |  
 ___ _   _| |__  ___| |__  _| |_| |_ 
/ __| | | | '_ \/ __| '_ \| |  _| __|
\__ \ |_| | |_) \__ \ | | | | | | |_ 
|___/\__,_|_.__/|___/_| |_|_|_|  \__|
                                                                     
"""

def limpar_console():
    os.system('cls' if os.name == 'nt' else 'clear')

def have_bin(name):
    bin_path = shutil.which(name)
    if bin_path:
        return bin_path

    
    local_path = os.path.join(os.getcwd(), name)
    if os.path.exists(local_path):
        return local_path

    go_path = os.path.expanduser(f"~/go/bin/{name}")
    if os.path.exists(go_path):
        return go_path

    return None

def carregar_dados(filepath):
    
    if not os.path.exists(filepath):
        return set()
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return {line.strip() for line in f if line.strip()}
    except Exception as e:
        print(f"[!] Erro ao carregar {filepath}: {e}")
        return set()

def comparar_dados(old_set, new_set, item_name):
    adicionados = new_set - old_set
    removidos = old_set - new_set
    mudancas = len(adicionados) + len(removidos)

    if mudancas == 0:
        print(f"  [+] {item_name}: Nenhuma mudança.")
        return 0

    print(f"  [!] {item_name}: {len(adicionados)} novos, {len(removidos)} removidos.")
    
    if adicionados:
        print(f"\n    [+] Novos {item_name} ({len(adicionados)}):")
        for item in sorted(list(adicionados))[:20]: 
            print(f"      + {item}")
        if len(adicionados) > 20: 
            print(f"      ... e mais {len(adicionados)-20}")

    return mudancas

def rodando_pipeline(domain, timeout=600):

    subfinder = have_bin("subfinder")
    dnsx = have_bin("dnsx")

    if not subfinder:
        print(f"[ERRO] 'subfinder' não encontrado no PATH ou ~/go/bin. Instale com: go install -v github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest")
        return []
    if not dnsx:
        print(f"[ERRO] 'dnsx' não encontrado no PATH ou ~/go/bin. Instale com: go install -v github.com/projectdiscovery/dnsx/cmd/dnsx@latest")
        return []

    subfinder_cmd = [subfinder, "-d", domain, "-silent", "-t", "50"] 
    dnsx_cmd = [dnsx, "-l", "-", "-j", "-recon"]

    print(f"[DEBUG] Executando pipeline...")

    try:
        p1 = subprocess.Popen(subfinder_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        
        p2 = subprocess.run(
            dnsx_cmd,
            stdin=p1.stdout,
            capture_output=True,
            text=True,
            timeout=timeout
        )
        
        p1.stdout.close()
        
        if p2.returncode != 0:
            print(f"[ERRO DNSX] Código {p2.returncode}")
            print(f"STDERR: {p2.stderr}") 
            return []

        stdout = p2.stdout or ""
        lines = [line.strip() for line in stdout.splitlines() if line.strip()]

        results = []
        for line in lines:
            try:
                obj = json.loads(line)
                entry = {
                    "host": obj.get("host") or obj.get("Host") or "",
                    "a": obj.get("a", []),
                    "aaaa": obj.get("aaaa", []),
                    "cname": obj.get("cname", []),
                    "mx": obj.get("mx", []),
                    "ns": obj.get("ns", [])
                }
                results.append(entry)
            except Exception:
                continue

        return results

    except subprocess.TimeoutExpired:
        print("[!] Timeout expirado na execução das ferramentas.")
        return []
    except Exception as e:
        print(f"[!] Erro crítico no pipeline: {e}")
        return []

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Rodando recon pipeline", formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("-d", "--domain", dest="target", required=True, help="Domínio alvo (ex: exemplo.com.br)")
    
    args = parser.parse_args()
    target = args.target

    limpar_console()
    print(title)

    nome_seguro = re.sub(r'[^A-Za-z0-9._-]', '_', target)
    output_dir = os.path.join("Resultados", nome_seguro)
    
    files = {
        "hosts": os.path.join(output_dir, f"subdominios_{nome_seguro}.txt"),
        "ips": os.path.join(output_dir, f"ips_{nome_seguro}.txt"),
        "map": os.path.join(output_dir, f"relacao_{nome_seguro}.txt"),
        "cname": os.path.join(output_dir, f"cnames_{nome_seguro}.txt")
    }

    dados_antigos = {k: set() for k in files}
    is_baseline_exists = os.path.isdir(output_dir)

    if is_baseline_exists:
        print(f"[CHECK] Carregando baseline de: {output_dir}")
        for key, path in files.items():
            dados_antigos[key] = carregar_dados(path)
        print(f"[INFO] {len(dados_antigos['hosts'])} hosts na baseline.")

    print(f"\n[RUN] Iniciando scan em: {target} (Aguarde...)")
    start_time = time.time()
    
    data = rodando_pipeline(target)
    
    end_time = time.time()
    print(f"[FIM] Tempo: {end_time - start_time:.2f}s | Resultados brutos: {len(data)}")

    if not data:
        print("[!] Nenhum resultado retornado. Verifique sua conexão ou se o domínio é válido.")
        sys.exit(0)

    processed = {
        "hosts": [], 
        "ips": [], 
        "cname": [], 
        "map": []
    }

    for entry in data:
        host = entry["host"]
        if host: 
            processed["hosts"].append(host)
        
        ips = entry["a"] + entry["aaaa"]
        if ips: 
            processed["ips"].extend(ips)
        
        if entry["cname"]: 
            processed["cname"].extend(entry["cname"])
        
        for ip in ips:
            processed["map"].append(f"{host} [{ip}]")

    new_sets = {
        "hosts": set(processed["hosts"]),
        "ips": set(processed["ips"]),
        "cname": set(processed["cname"]),
        "map": set(processed["map"])
    }

    print("\n" + "="*50)
    print(f" RELATÓRIO DE MUDANÇAS: {target}")
    print("="*50)
    
    mudancas_totais = 0
    mudancas_totais += comparar_dados(dados_antigos["hosts"], new_sets["hosts"], "Subdomínios")
    mudancas_totais += comparar_dados(dados_antigos["ips"], new_sets["ips"], "IPs Únicos")
    mudancas_totais += comparar_dados(dados_antigos["cname"], new_sets["cname"], "CNAMEs")

    if mudancas_totais == 0:
        print("\n[OK] Nenhuma mudança detectada em relação à última execução.")
    else:
        print(f"\n[ATENÇÃO] {mudancas_totais} mudanças detectadas. Arquivos atualizados.")

    try:
        os.makedirs(output_dir, exist_ok=True)
        for key, path in files.items():
            content = "\n".join(sorted(list(new_sets[key])))
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)
        
        print(f"\n[SUCESSO] Todos os resultados salvos em:\n -> {output_dir}")

    except Exception as e:
        print(f"[ERRO] Falha ao salvar arquivos: {e}")
