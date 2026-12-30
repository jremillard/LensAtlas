"""Infrared zoom relay telescope, 6 elements, 168.5 to 811.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d10, d12, d13
    1: (149.6314, 102.3112, 14.1986, 43.2308, 172.1561),
    2: (112.9792, 93.8276, 27.3304, 75.2094, 172.2072),
    3: (81.5086, 91.059, 31.3436, 105.4862, 172.4667),
    4: (54.7624, 91.3384, 17.6022, 145.6944, 173.3063),
    5: (26.4668, 102.362, 17.018, 163.5252, 172.9984),
}

ASPHERES = {  # surface: K
    1: (-1.0,),
    11: (-1.0,),
}  # fmt: skip


def rows(d6, d8, d10, d12, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (548.902433, 8.580653, 4.003),  # 1
        (1267.095789, 186.483041, None),
        (85.977095, 4.411015, 2.407),
        (73.771684, 149.844582, None),
        (162.943642, 9.385097, 4.003),  # 5
        (274.099249, d6, None),
        (-38.703682, 2.802814, 2.407),
        (-69.892697, d8, None),
        (-288.088426, 7.48919, 4.003),
        (-184.754139, d10, None),  # 10
        (277.067924, 7.586447, 4.003),
        (494.075644, d12, None),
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
print(json.dumps(out))
