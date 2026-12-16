; Installateur Windows de RT4D CPS Editor (Inno Setup 6).
; Installation par utilisateur, sans droits d'administrateur : la mise à jour
; automatique peut ainsi remplacer RT4D-CPS-Editor.exe.
#ifndef MyVersion
  #define MyVersion "0.0.0"
#endif

[Setup]
AppId={{66E5A279-A7A9-4566-8FB0-439943F3ED21}
AppName=RT4D CPS Editor
AppVersion={#MyVersion}
AppPublisher=EA1NK - Shawn (fork of F4JCF/rt4d-programmer)
AppPublisherURL=https://github.com/ea1nk/rt4d-programmer
DefaultDirName={localappdata}\Programs\RT4D-CPS-Editor
DefaultGroupName=RT4D CPS Editor
PrivilegesRequired=lowest
DisableProgramGroupPage=yes
OutputDir=dist
OutputBaseFilename=RT4D-CPS-Editor-Setup-{#MyVersion}
SetupIconFile=icon.ico
UninstallDisplayIcon={app}\RT4D-CPS-Editor.exe
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
CloseApplications=yes

[Languages]
Name: "fr"; MessagesFile: "compiler:Languages\French.isl"
Name: "en"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[Files]
Source: "dist\RT4D-CPS-Editor.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\RT4D CPS Editor"; Filename: "{app}\RT4D-CPS-Editor.exe"
Name: "{group}\{cm:UninstallProgram,RT4D CPS Editor}"; Filename: "{uninstallexe}"
Name: "{userdesktop}\RT4D CPS Editor"; Filename: "{app}\RT4D-CPS-Editor.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\RT4D-CPS-Editor.exe"; Description: "{cm:LaunchProgram,RT4D CPS Editor}"; Flags: nowait postinstall skipifsilent
