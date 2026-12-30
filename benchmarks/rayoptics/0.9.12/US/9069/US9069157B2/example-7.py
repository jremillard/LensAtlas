"""Projection zoom lens, 14 elements, 1 to 2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d9, d11, d16, d28
    1: (0.0282, 0.0407, 1.1234, 0.1101, -8.873e-05),
    2: (0.5219, 0.0534, 0.5932, 0.1339, -6.54238e-05),
    3: (1.1317, 0.0705, 0.0568, 0.0434, -7.74558e-05),
}


def rows(d5, d9, d11, d16, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (2.3792, 0.0484, 1.8044),  # 1
        (1.0203, 0.1827, 1.62299),
        (6.165, 0.0047, None),
        (1.1435, 0.1159, 1.48749),
        (2.118, d5, None),  # 5
        (1.4478, 0.0391, 1.7432),
        (0.752, 0.1433, None),
        (-1.4335, 0.0562, 1.51742),
        (0.7584, d9, None),
        (0.9265, 0.0796, 1.8061),  # 10
        (6.9536, d11, None),
        (1.1093, 0.0526, 1.7552),
        (0.7075, 0.0945, 1.48749),
        (25.9775, 0.0047, None),
        (1.0443, 0.0793, 1.48749),  # 15
        (-3.2331, d16, None),
        (0.4149, 0.1661, 1.6223),
        (-2.1966, 0.0079, None),
        (-2.0308, 0.0469, 1.7432),
        (0.2798, 0.0065, None),  # 20
        (0.277, 0.0483, 1.48749),
        (0.3257, 0.0778, None),
        (0.6568, 0.0379, 1.76182),
        (0.3982, 0.0394, None),
        (0.4535, 0.0539, 1.713),  # 25
        (1.4398, 0.6712, None),
        (0.0, 0.0469, 1.50847),
        (0.0, d28, None),  # 28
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
