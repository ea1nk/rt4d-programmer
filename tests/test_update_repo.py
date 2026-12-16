"""The updater must follow this fork's releases, never the original repository's."""
from rt4dprog import updater, updates

FORK = "ea1nk/rt4d-programmer"


def test_update_links_point_to_this_fork():
    assert updates.REPO == updater.REPO == FORK
    for url in (updates.API_LATEST, updates.RELEASES_PAGE, updater.API, updater.PAGE):
        assert FORK in url
        assert "F4JCF/" not in url


def test_application_name_and_settings_migration(tmp_path, monkeypatch):
    """The program is called RT4D CPS Editor and imports the settings saved under the old name once."""
    import pytest
    from rt4dprog import APP_NAME, settings
    assert APP_NAME == "RT4D CPS Editor"
    QtCore = pytest.importorskip("PySide6.QtCore")
    QtCore.QSettings.setPath(QtCore.QSettings.NativeFormat, QtCore.QSettings.UserScope, str(tmp_path))
    QtCore.QSettings.setPath(QtCore.QSettings.IniFormat, QtCore.QSettings.UserScope, str(tmp_path))
    monkeypatch.setattr(settings, "ORG", "TestOrgNew")
    monkeypatch.setattr(settings, "OLD_ORG", "TestOrgOld")
    old = QtCore.QSettings(settings.OLD_ORG, settings.OLD_APP)
    old.setValue("language", "es")
    old.sync()
    s = settings.app_settings()
    assert s.value("language") == "es"
    s.setValue("language", "en")
    s.sync()
    assert settings.app_settings().value("language") == "en"        # not overwritten the second time
    assert s.contains(settings.MARK)
    old.clear()
    s.clear()
