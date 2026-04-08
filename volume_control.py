import numpy as np
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

class VolumeControl:
    def __init__(self):
        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        self.volume = cast(interface, POINTER(IAudioEndpointVolume))
        self.vol_min, self.vol_max = self.volume.GetVolumeRange()[:2]

    def set_volume(self, length):
        vol = np.interp(length, [30, 200], [self.vol_min, self.vol_max])
        self.volume.SetMasterVolumeLevel(vol, None)
        return vol