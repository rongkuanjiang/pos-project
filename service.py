import win32serviceutil
import win32service
import win32event
import servicemanager
import socket
import sys
import time

from main import job


class MyService(win32serviceutil.ServiceFramework):
    _svc_name_ = "SalesUploadService"
    _svc_display_name_ = "Chemin de Moda POS Sales Upload Service"
    stop_command_received = False

    def __init__(self, args):
        win32serviceutil.ServiceFramework.__init__(self, args)
        self.is_alive = win32event.CreateEvent(None, 0, 0, None)
        socket.setdefaulttimeout(60)

    def SvcStop(self):
        self.stop_command_received = True
        self.ReportServiceStatus(win32service.SERVICE_STOP_PENDING)
        win32event.SetEvent(self.is_alive)

    def SvcDoRun(self):
        servicemanager.LogMsg(
            servicemanager.EVENTLOG_INFORMATION_TYPE,
            servicemanager.PYS_SERVICE_STARTED,
            (self._svc_name_, ""),
        )
        self.main()

    def main(self):
        # Your logic here
        #extract_data_and_post_to_endpoint()
        # os.system('python main.py')
        while True:
            # Check if stop command is received
            if self.stop_command_received:
                break

            # Wait for 1 minute before running again
            job()
            for i in range(60):
                if self.stop_command_received:
                    break
                time.sleep(1)

if __name__ == "__main__":
    if len(sys.argv) == 1:
        servicemanager.Initialize()
        servicemanager.PrepareToHostSingle(MyService)
        servicemanager.StartServiceCtrlDispatcher()
    else:
        win32serviceutil.HandleCommandLine(MyService)
