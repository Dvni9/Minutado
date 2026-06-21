@echo off
setlocal

set "BASEDIR=%~dp0"
cd /d "%BASEDIR%"

where java >nul 2>&1
if errorlevel 1 (
  echo Java no esta disponible en PATH.
  echo Instala Java 8 (JRE o JDK) y vuelve a intentar.
  pause
  exit /b 1
)

if exist "Minutar.jar" (
  java -jar "Minutar.jar"
) else if exist "store\Minutar.jar" (
  java -jar "store\Minutar.jar"
) else (
  echo No se encuentra Minutar.jar ni store\Minutar.jar.
  pause
  exit /b 1
)

