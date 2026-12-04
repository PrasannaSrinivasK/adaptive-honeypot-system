import logging

from pymodbus.server.sync import StartTcpServer
from pymodbus.datastore import ModbusSequentialDataBlock
from pymodbus.datastore import ModbusSlaveContext, ModbusServerContext

logging.basicConfig()
log = logging.getLogger()
log.setLevel(logging.INFO)


def run_server():
    store = ModbusSlaveContext(
        hr=ModbusSequentialDataBlock(0, [17] * 100)
    )

    context = ModbusServerContext(slaves=store, single=True)

    print("[+] SCADA Modbus server running on port 5020")

    StartTcpServer(context, address=("0.0.0.0", 5020))


if __name__ == "__main__":
    run_server()
