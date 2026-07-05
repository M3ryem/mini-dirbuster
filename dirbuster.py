import os
import sys
import requests
from colorama import Fore, Style, init
from concurrent.futures import ThreadPoolExecutor
from threading import Lock

# Colorama'yı terminal renkleri için hazırla
init(autoreset=True)

# Ekrana ve dosyaya aynı anda yazarken çakışma olmaması için kilit (Lock) oluşturuyoruz
print_lock = Lock()

def show_banner():
    banner = f"""
    {Fore.CYAN}==================================================
    {Fore.GREEN}       MINI DIRBUSTER V2 - MULTI-THREADED SCANNER   
    {Fore.CYAN}==================================================
    """
    print(banner)

def check_directory(directory, target_url, report_file, lock):
    """Her bir thread (işçi) bu fonksiyonu çalıştıracak."""
    full_url = f"{target_url}/{directory}"
    
    try:
        # İstek gönder (allow_redirects=False yönlendirmeleri otomatik takip etmesin diye)
        response = requests.get(full_url, timeout=5, allow_redirects=False)
        
        output_line = ""
        # HTTP Durum koduna göre çıktıyı hazırla
        if response.status_code == 200:
            output_line = f"[+] Bulundu (200 OK): {full_url}"
            color_output = f"{Fore.GREEN}{output_line}"
        elif response.status_code in [301, 302]:
            output_line = f"[~] Yönlendirme ({response.status_code}): {full_url} -> {response.headers.get('Location', '')}"
            color_output = f"{Fore.BLUE}{output_line}"
        elif response.status_code == 403:
            output_line = f"[-] Yasaklı (403 Forbidden): {full_url}"
            color_output = f"{Fore.RED}{output_line}"

        # Eğer anlamlı bir sonuç bulduysak ekrana bas ve rapora yaz
        if output_line:
            # Lock kullanarak sadece tek bir thread'in aynı anda yazmasını sağlıyoruz
            with lock:
                print(color_output) # Terminale renkli bas
                if report_file:
                    with open(report_file, "a", encoding="utf-8") as f:
                        f.write(output_line + "\n") # Dosyaya normal metin olarak yaz

    except requests.ConnectionError:
        pass # Hız kesmemek için bağlantı hatalarını sessizce geçiyoruz
    except requests.Timeout:
        pass
    except Exception:
        pass

def scan_directories(target_url, wordlist_file, report_file, thread_count):
    if target_url.endswith('/'):
        target_url = target_url[:-1]

    if not os.path.exists(wordlist_file):
        print(f"{Fore.RED}[!] Hata: {wordlist_file} dosyası bulunamadı.")
        return

    # Wordlist'teki tüm kelimeleri önce bir listeye okuyalım
    directories = []
    with open(wordlist_file, 'r', encoding='utf-8') as file:
        for line in file:
            dir_name = line.strip()
            if dir_name:
                directories.append(dir_name)

    print(f"{Fore.YELLOW}[*] Tarama başlatılıyor: {target_url}")
    print(f"{Fore.YELLOW}[*] İş Parçacığı (Thread) Sayısı: {thread_count}")
    print(f"{Fore.YELLOW}[*] Sonuçlar şuraya kaydedilecek: {report_file}\n" + "-"*50)

    # Rapor dosyasını sıfırla/yeni başlık at
    with open(report_file, "w", encoding="utf-8") as f:
        f.write(f"--- MINI DIRBUSTER TARAMA RAPORU ---\nHedef: {target_url}\n\n")

    # ThreadPoolExecutor ile eşzamanlı işçileri yönetiyoruz
    try:
        with ThreadPoolExecutor(max_workers=thread_count) as executor:
            # Her bir dizin için check_directory fonksiyonunu arka arkaya (paralel) tetikle
            for directory in directories:
                executor.submit(check_directory, directory, target_url, report_file, print_lock)
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}[!] Tarama kullanıcı tarafından durduruldu.")
        sys.exit()

if __name__ == "__main__":
    show_banner()
    
    target = input("Hedef URL (örn: http://example.com): ").strip()
    wlist = input("Wordlist yolu (Varsayılan 'wordlist.txt'): ").strip()
    threads = input("Thread Sayısı (Hız) (Varsayılan 10): ").strip()
    
    if not wlist:
        wlist = "wordlist.txt"
    if not threads:
        thread_count = 10
    else:
        thread_count = int(threads)
        
    if not target.startswith("http://") and not target.startswith("https://"):
        target = "http://" + target

    report = "scan_report.txt"
    scan_directories(target, wlist, report, thread_count)
    print(f"\n{Fore.CYAN}[+] Tarama tamamlandı. Sonuçlar '{report}' dosyasına kaydedildi.")