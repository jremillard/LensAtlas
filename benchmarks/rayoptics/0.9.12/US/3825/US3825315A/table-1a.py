"""Infrared zoom relay telescope, 6 elements, 203.2 to 1016 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d12, d13
    1: (61.2648, 97.0026, 158.2674, 174.1395),
    2: (79.4004, 89.9922, 147.1676, 173.8026),
    3: (99.2886, 86.1822, 131.0894, 173.5912),
    4: (120.2944, 85.0392, 111.2266, 173.3671),
    5: (141.4272, 86.4108, 88.7222, 173.1154),
    6: (161.3916, 90.4494, 64.7192, 172.9214),
    7: (178.4858, 97.79, 40.2844, 172.6218),
}

ASPHERES = {  # surface: K
    1: (-1.0,),
    11: (-1.0,),
}  # fmt: skip


def rows(d6, d8, d12, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (629.1326, 13.2842, 4.003),  # 1
        (1428.5976, 218.8972, None),
        (152.4254, 5.0546, 4.003),
        (126.238, 198.2724, None),
        (182.1688, 6.2738, 4.003),  # 5
        (329.1586, d6, None),
        (-40.3352, 2.794, 2.407),
        (-87.2236, d8, None),
        (-351.3074, 7.4676, 4.003),
        (-182.0926, 0.5842, None),  # 10
        (251.7902, 7.6454, 4.003),
        (342.1634, d12, None),
        (0.0, d13, None),  # 13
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
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = abs(focal_length(lens))
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = abs(focal_length(lens))
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = abs(focal_length(lens))
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = abs(focal_length(lens))
print(json.dumps(out))
