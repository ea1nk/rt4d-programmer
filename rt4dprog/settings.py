"""Application settings (QSettings), with a one-time import of the settings saved under the
previous application name (the program used to be called "RT4D Programmer")."""
ORG, APP = "EA1NK", "RT4D-CPS-Editor"
OLD_ORG, OLD_APP = "F4JCF", "RT4D-Programmer"
MARK = "_imported_old_settings"


def app_settings():
    from PySide6.QtCore import QSettings
    s = QSettings(ORG, APP)
    s.setFallbacksEnabled(False)          # macOS: do not mix in system-wide preferences
    if not s.contains(MARK):
        old = QSettings(OLD_ORG, OLD_APP)
        old.setFallbacksEnabled(False)
        for k in old.allKeys():
            s.setValue(k, old.value(k))
        s.setValue(MARK, True)
        s.sync()
    return s
