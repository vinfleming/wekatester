from logging import getLogger

log = getLogger(__name__)

def start_fio_servers(servers, fio_bin='/tmp/fio'):

    for server in servers:
        server.run_unending(fio_bin + " --server")

