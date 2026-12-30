"""Zoom lens, 15 elements, 12.42 to 69.46 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.62  # no value depends on it

POSITIONS = {  # d6, d11, d13, d33
    1: (1.353, 28.431, 2.877, 6.537748),
    2: (17.74, 8.774, 6.147, 6.537549),
    3: (27.135, 4.242, 1.284, 6.537711),
}

ASPHERES = {  # surface: K
    20: (-0.1208,),
}  # fmt: skip


def rows(d6, d11, d13, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (163.4077, 1.5, 1.78472),  # 1
        (48.4737, 1.0, None),
        (49.3624, 9.3, 1.62041),
        (-111.7425, 0.1, None),
        (36.1884, 6.4, 1.6968),  # 5
        (82.5047, d6, None),
        (97.862, 1.0, 1.6968),
        (15.26, 4.5, None),
        (-21.833, 1.0, 1.7725),
        (20.759, 4.5, 1.84666),  # 10
        (-299.975, d11, None),
        (-31.021, 1.5, 1.62041),
        (0.0, d13, None),
        (-183.0, 3.0, 1.62041),
        (-34.708, 0.1, None),  # 15
        (197.059, 4.0, 1.617),
        (-47.202, 4.0, None),
        (150.0626, 3.54, 1.49216),
        (-93.0622, 0.1, None),
        (16.0266, 6.5, 1.49216),  # 20
        (0.0, 1.04, None),
        (-242.654, 2.09, 1.84666),
        (28.103, 6.36, None),
        (28.457, 2.8, 1.8061),
        (56.333, 1.78, None),  # 25
        (16.743, 2.0, 1.80518),
        (10.169, 9.0, None),
        (15.319, 5.0, 1.617),
        (-141.112, 0.26, None),
        (0.0, 3.1, 1.51633),  # 30
        (0.0, 0.05, None),
        (0.0, 3.4, 1.45875),
        (0.0, d33, None),  # 33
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
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
