"""Relay of an endoscope with six plastic and glass rods, 1 : 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 0.5  # of the object

ASPHERES = {  # surface: K
    1: (0.048,),
    2: (0.56,),
    5: (0.56,),
    6: (0.048,),
    7: (0.048,),
    8: (0.56,),
    11: (0.56,),
    12: (0.048,),
    13: (0.048,),
    14: (0.56,),
    17: (0.56,),
    18: (0.048,),
    19: (0.048,),
    20: (0.56,),
    23: (0.56,),
    24: (0.048,),
    25: (0.048,),
    26: (0.56,),
    29: (0.56,),
    30: (0.048,),
    31: (0.048,),
    32: (0.56,),
    35: (0.56,),
    36: (0.048,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.386, 10.257, 1.585),  # 1
    (6.199, 0.936, 1.541),
    (0.0, 26.72, 1.517),
    (0.0, 0.936, 1.541),
    (-6.199, 10.257, 1.585),  # 5
    (-16.386, 0.5, None),
    (16.386, 10.257, 1.585),
    (6.199, 0.936, 1.541),
    (0.0, 26.72, 1.517),
    (0.0, 0.936, 1.541),  # 10
    (-6.199, 10.257, 1.585),
    (-16.386, 1.0, None),
    (16.386, 10.257, 1.585),
    (6.199, 0.936, 1.541),
    (0.0, 26.72, 1.517),  # 15
    (0.0, 0.936, 1.541),
    (-6.199, 10.257, 1.585),
    (-16.386, 0.5, None),
    (16.386, 10.257, 1.585),
    (6.199, 0.936, 1.541),  # 20
    (0.0, 26.72, 1.517),
    (0.0, 0.936, 1.541),
    (-6.199, 10.257, 1.585),
    (-16.386, 1.0, None),
    (16.386, 10.257, 1.585),  # 25
    (6.199, 0.936, 1.541),
    (0.0, 26.72, 1.517),
    (0.0, 0.936, 1.541),
    (-6.199, 10.257, 1.585),
    (-16.386, 0.5, None),  # 30
    (16.386, 10.257, 1.585),
    (6.199, 0.936, 1.541),
    (0.0, 26.72, 1.517),
    (0.0, 0.936, 1.541),
    (-6.199, 10.257, 1.585),  # 35
    (-16.386, 0.1602842, None),  # 36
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
