"""US5764399A/table-2: f-theta laser scanning lens with toroids. RayOptics 0.9.12.

First-order data do not fit the toroids, so the focal length in YZ is taken from a real ray close
to the axis. The rays start on a plane 10 mm in front of the lens.
"""

import json

import numpy as np
from opticalglass.opticalmedium import InterpolatedMedium
from rayoptics.elem.profiles import YToroid
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

WAVELENGTHS = (770.0, 780.0, 790.0)
MAIN = 780.0
START = 10.0
STOP = 3


def glass(name, *indices):
    return InterpolatedMedium(name, pairs=list(zip(WAVELENGTHS, indices)))


BSL7 = glass("S-BSL7", 1.510934, 1.5107229, 1.5105174)
TIM22 = glass("S-TIM22", 1.6359261, 1.6355023, 1.635093)
LAL14 = glass("S-LAL14", 1.6885263, 1.6882085, 1.6878997)
PHM52 = glass("S-PHM52", 1.611621, 1.6113792, 1.6111447)
TIH53 = glass("S-TIH53", 1.8255457, 1.8248082, 1.8240979)

ROWS = [  # radius in YZ (0 is flat), thickness, material, radius in XZ of a toroid
    (0.0, 4.0, BSL7, 43.41),
    (0.0, 84.91, None, None),
    (0.0, 86.092, None, None),  # stop
    (-492.986, 12.0, TIM22, None),
    (0.0, 11.655, None, 93.437),
    (931.218, 31.146, LAL14, None),
    (-211.607, 27.789, None, -49.255),
    (-798.65, 31.318, PHM52, None),
    (-175.702, 10.0, None, None),
    (-163.479, 10.0, TIH53, None),
    (-336.553, 282.372, None, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=5.0)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=27.8, flds=[0.0, 13.9, 27.8])
osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
sm.do_apertures = False
sm.gaps[0].thi = START
for i, (radius, thickness, material, radius_x) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *([material] if material else [])])
    if radius_x:
        sm.ifcs[i].profile = YToroid(c=1 / radius if radius else 0.0, cR=1 / radius_x)
    if i == STOP:
        sm.set_stop()
opm.update_model()


start, direction = np.array([0.0, 1e-3, 0.0]), np.array([0.0, 0.0, 1.0])
ray = trace.trace(sm, start, direction, MAIN)[0]
print(json.dumps({"f": float(-1e-3 / (ray[-2][1][1] / ray[-2][1][2]))}))
