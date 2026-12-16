"""The updater must follow this fork's releases, never the original repository's."""
from rt4dprog import updater, updates

FORK = "ea1nk/rt4d-programmer"


def test_update_links_point_to_this_fork():
    assert updates.REPO == updater.REPO == FORK
    for url in (updates.API_LATEST, updates.RELEASES_PAGE, updater.API, updater.PAGE):
        assert FORK in url
        assert "F4JCF/" not in url
