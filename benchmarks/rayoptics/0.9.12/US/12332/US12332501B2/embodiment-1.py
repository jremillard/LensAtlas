"""Eyepiece, 6 elements, 15.45 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.77  # no value depends on it

ASPHERES = {  # surface: K
    1: (-23.64223,),
    2: (2.346406,),
    3: (-1.502489,),
    4: (-29.96748,),
    5: (-5.644118,),
    6: (-0.8523651,),
    7: (0.2317208,),
    8: (-67.15394,),
    9: (-868.2302,),
    10: (-1.82642,),
    11: (-2.258119,),
    12: (-0.384136,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (33.06545, 6.632873, 1.729164),  # 1
    (-28.27888, 1.053178, None),
    (-9.195501, 2.001998, 1.639727),
    (-24.29432, 0.1084755, None),
    (-45.76347, 3.757742, 1.740999),  # 5
    (-14.11227, 0.09999886, None),
    (15.25145, 6.408605, 1.816001),
    (330.2366, 0.9932179, None),
    (-86.7479, 1.999999, 1.66059),
    (14.4985, 0.3477096, None),  # 10
    (14.92282, 2.142428, 1.802793),
    (9.994115, 4.037318, None),  # 12
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=ASPHERES[i][0])
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
