import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_errbot_binary(host):
    errbot = host.run('/opt/errbot/venv/bin/errbot --version')
    assert errbot.rc == 0
    assert 'errbot' in (errbot.stdout or '').lower()


def test_errbot_config(host):
    f = host.file('/opt/errbot/config.py')
    assert f.exists
    assert f.contains('BACKEND')
