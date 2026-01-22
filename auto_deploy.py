import os
import shutil
import subprocess
import textwrap
import json

def run_cmd(cmd):
    print(f"  > {cmd}")
    return subprocess.run(cmd, shell=True, text=True, capture_output=True)

def ensure_folder(path):
    os.makedirs(path, exist_ok=True)

def write_file(path, content, force=False):
    if not force and os.path.exists(path):
        print(f"    ⏭️ {path} już istnieje - pomijam")
        return False
    ensure_folder(os.path.dirname(path) or ".")
    with open(path, "w", encoding="utf-8") as f:
        f.write(textwrap.dedent(content).lstrip())
    return True

def clean_and_fix_files():
    print("\n🛠️ KROK 1: Przygotowanie projektu (wzór: działający projekt)")

    # Struktura bez src/ - wszystko w rootu jak w działającym projekcie
    
    # Przeniesienie folderów TYLKO jeśli istnieją i są poza rootem
    code_folders = ["components", "services", "hooks", "utils", "assets", "styles", "lib", "types"]
    for folder in code_folders:
        if os.path.isdir(folder):
            print(f"    ✅ Folder '{folder}' pozostaje w rootu")

    # ========== PACKAGE.JSON (dokładnie jak w działającym projekcie) ==========
    print("\n    🔧 Tworzę package.json (z lucide-react i React 19)")
    
    package_data = {
        "name": "biznexus-ai",
        "private": True,
        "version": "0.0.0",
        "type": "module",
        "scripts": {
            "dev": "vite",
            "build": "vite build",
            "preview": "vite preview"
        },
        "dependencies": {
            "react": "^19.2.3",
            "react-dom": "^19.2.3",
            "lucide-react": "^0.562.0"
        },
        "devDependencies": {
            "@types/node": "^22.14.0",
            "@types/react": "^19.0.0",
            "@types/react-dom": "^19.0.0",
            "@vitejs/plugin-react": "^5.0.0",
            "typescript": "~5.8.2",
            "vite": "^6.2.0"
        }
    }
    
    with open("package.json", "w", encoding="utf-8") as f:
        json.dump(package_data, f, indent=2)
    print("    ✅ package.json gotowy (React 19 + lucide-react)")

    # ========== INDEX.HTML ==========
    print("\n    🔧 Tworzę index.html")
    html = """
    <!DOCTYPE html>
    <html lang="pl">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>BizNexus AI</title>
        <script src="https://cdn.tailwindcss.com"></script>
    </head>
    <body>
        <div id="root"></div>
        <script type="module" src="/index.tsx"></script>
    </body>
    </html>
    """
    write_file("index.html", html, force=True)
    print("    ✅ index.html → entry /index.tsx")

    # ========== INDEX.TSX ==========
    print("\n    🔧 Tworzę index.tsx")
    index_tsx = """
    import React from 'react';
    import ReactDOM from 'react-dom/client';
    import App from './App';

    ReactDOM.createRoot(document.getElementById('root')!).render(
      <React.StrictMode>
        <App />
      </React.StrictMode>
    );
    """
    write_file("index.tsx", index_tsx, force=True)
    print("    ✅ index.tsx gotowy")

    # ========== APP.TSX (tylko fallback) ==========
    if not os.path.exists("App.tsx"):
        print("\n    🔧 Brak App.tsx - tworzę podstawowy")
        app_tsx = """
        import React from 'react';
        import { Heart, Sparkles, Rocket } from 'lucide-react';

        export default function App() {
          return (
            <div className="min-h-screen bg-gradient-to-br from-purple-50 via-pink-50 to-blue-50 flex items-center justify-center p-8">
              <div className="max-w-2xl text-center">
                <div className="inline-flex items-center space-x-2 mb-6 px-4 py-2 bg-white/80 rounded-full shadow-sm">
                  <Sparkles className="text-purple-500" size={20} />
                  <span className="font-semibold text-gray-700">Vercel Deployment Success!</span>
                </div>
                
                <h1 className="text-5xl md:text-6xl font-bold mb-6 bg-gradient-to-r from-purple-600 to-pink-600 bg-clip-text text-transparent">
                  BizNexus AI
                </h1>
                
                <p className="text-xl text-gray-600 mb-8 leading-relaxed">
                  Aplikacja działa poprawnie na Vercel! Możesz teraz podmienić zawartość <code className="px-2 py-1 bg-gray-100 rounded">App.tsx</code> na swoje komponenty.
                </p>
                
                <div className="flex items-center justify-center space-x-4">
                  <Rocket className="text-blue-500 animate-bounce" size={32} />
                  <Heart className="text-pink-500 animate-pulse" size={32} />
                </div>
              </div>
            </div>
          );
        }
        """
        write_file("App.tsx", app_tsx)
        print("    ✅ Fallback App.tsx utworzony")
    else:
        print("    ✅ App.tsx istnieje - zachowuję oryginalny")

    # ========== VITE.CONFIG.TS ==========
    print("\n    🔧 Tworzę vite.config.ts")
    vite_cfg = """
    import { defineConfig } from 'vite';
    import react from '@vitejs/plugin-react';

    export default defineConfig({
      plugins: [react()],
      resolve: {
        alias: {
          '@': '/',
        },
      },
    });
    """
    write_file("vite.config.ts", vite_cfg, force=True)
    print("    ✅ vite.config.ts")

    # ========== TSCONFIG.JSON ==========
    print("\n    🔧 Tworzę tsconfig.json")
    tsconfig = """
    {
      "compilerOptions": {
        "target": "ES2022",
        "experimentalDecorators": true,
        "useDefineForClassFields": false,
        "module": "ESNext",
        "lib": ["ES2022", "DOM", "DOM.Iterable"],
        "skipLibCheck": true,
        "types": ["node"],
        "moduleResolution": "bundler",
        "isolatedModules": true,
        "moduleDetection": "force",
        "allowJs": true,
        "jsx": "react-jsx",
        "paths": {
          "@/*": ["./*"]
        },
        "allowImportingTsExtensions": true,
        "noEmit": true
      }
    }
    """
    write_file("tsconfig.json", tsconfig, force=True)
    print("    ✅ tsconfig.json")

    # ========== .GITIGNORE ==========
    gitignore = """
    node_modules
    dist
    dist-ssr
    *.local
    .DS_Store
    .vscode
    .idea
    """
    write_file(".gitignore", gitignore, force=True)
    print("    ✅ .gitignore")

    print("\n✅ Wszystkie pliki konfiguracyjne gotowe!")

def setup_git_and_deploy():
    print("\n🚀 KROK 2: Git + GitHub + Deploy")

    repo_name = input("Podaj nazwę repozytorium: ").strip()
    if not repo_name:
        print("❌ Brak nazwy!")
        return

    # Cleanup
    if os.path.exists(".git"):
        run_cmd("attrib -h -r -s .git /s /d")
        run_cmd("rd /s /q .git")

    run_cmd("git init")
    run_cmd("git add .")
    run_cmd('git commit -m "Working Vercel setup: React 19 + lucide-react + Tailwind"')
    run_cmd("git branch -M main")

    print(f"\n📦 Tworzę '{repo_name}' i pushuję...")
    result = run_cmd(f"gh repo create {repo_name} --public --source=. --remote=origin --push")
    
    if result.returncode == 0:
        print("\n✅ SUKCES! Repozytorium wypchnięte na GitHub!")
        print("\n📋 Ustawienia w Vercel:")
        print("   • Build Command: npm run build")
        print("   • Output Directory: dist")
        print("   • Install Command: npm install")
    else:
        print(f"\n❌ Błąd: {result.stderr}")

if __name__ == "__main__":
    print("=" * 60)
    print("  VERCEL DEPLOYMENT - AUTO FIX SCRIPT")
    print("  Bazowany na działającym projekcie Pauliny Olkiewicz")
    print("=" * 60)
    
    clean_and_fix_files()
    setup_git_and_deploy()
    
    print("\n" + "=" * 60)
    print("  ✅ GOTOWE!")
    print("=" * 60)
    input("\nNaciśnij Enter, aby zakończyć...")
