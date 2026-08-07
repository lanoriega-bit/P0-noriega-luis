# Guía rápida para completar POE1 en Windows

## 1. Verificar programas

Abra PowerShell y ejecute:

```powershell
python --version
git --version
```

## 2. Abrir la carpeta del proyecto

Descomprima esta carpeta en Documentos y luego ejecute, ajustando la ruta:

```powershell
cd "$HOME\Documents\P0-noriega-luis"
```

## 3. Crear el ambiente virtual

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

No se debe subir la carpeta `.venv` a GitHub. Ya está incluida en `.gitignore`.

## 4. Completar la versión de Python en README.md

Ejecute:

```powershell
python --version
```

Copie el resultado y reemplace en `README.md` la frase:

```text
COMPLETAR con la salida de python --version
```

## 5. Generar la información del computador

```powershell
python src/system_info.py
```

Compruebe que se creó:

```text
data/system_info.json
```

## 6. Ejecutar pruebas

```powershell
python -m pytest
```

Debe indicar que las pruebas fueron aprobadas.

## 7. Iniciar Git y realizar dos commits reales

Configure su nombre y correo si nunca ha usado Git:

```powershell
git config --global user.name "Luis Noriega"
git config --global user.email "SU_CORREO_DE_GITHUB"
```

Inicialice el repositorio:

```powershell
git init
git branch -M main
```

### Primer commit: configuración y documentación

```powershell
git add .gitignore requirements.txt README.md AGENTS.md GUIA_POE1_WINDOWS.md
git commit -m "Configura ambiente y documentación inicial"
```

### Segundo commit: código, prueba e información del computador

```powershell
git add src tests data
git commit -m "Agrega código inicial y datos del sistema"
```

Revise el historial:

```powershell
git log --oneline
```

## 8. Crear el repositorio público en GitHub

En GitHub cree un repositorio público llamado:

```text
P0-noriega-luis
```

Créelo vacío: no agregue README, `.gitignore` ni licencia desde GitHub.

Luego copie desde GitHub los comandos para conectar el repositorio. Normalmente
se ven así:

```powershell
git remote add origin https://github.com/SU_USUARIO/P0-noriega-luis.git
git push -u origin main
```

## 9. Obtener el hash corto para Canvas

```powershell
git rev-parse --short HEAD
```

## 10. Texto para entregar en Canvas

```text
Nombre: Luis Noriega

Repositorio:
https://github.com/SU_USUARIO/P0-noriega-luis

Commit POE1:
PEGAR_HASH_CORTO

Estado:
Configuré el ambiente, generé la información del computador e implementé una
primera versión ejecutable de mimatmul con pruebas iniciales.
```
