; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{E49E99C9-B09F-5FFA-90AD-BB699BB7B9C1}
AppName=LED Boxing
AppVersion={#AppVersion}
AppVerName=LED Boxing {#AppVersion}
DefaultDirName={autopf}\LED Boxing
DefaultGroupName=LED Boxing
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDBoxingSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDBoxing.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDBoxing\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Boxing"; Filename: "{app}\LEDBoxing.exe"
Name: "{autodesktop}\LED Boxing"; Filename: "{app}\LEDBoxing.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDBoxing.exe"; Description: "&Play LED Boxing now"; Flags: nowait postinstall skipifsilent
