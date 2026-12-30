"""Zoom lens, 14 elements, 1 to 5.52 mm, f/1.25 to 1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.049  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d26
    1: (0.1609, 3.0545, 1.4262, 0.4587, 0.801763),
    2: (1.6699, 1.5455, 0.7754, 1.1096, 0.7945975),
    3: (2.3304, 0.885, 0.1155, 1.7695, 0.8084649),
}


def rows(d5, d10, d11, d16, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (15.2954, 0.2173, 1.80518),  # 1
        (5.0694, 0.6941, 1.51633),
        (-9.998, 0.0181, None),
        (3.1081, 0.3561, 1.63854),
        (7.8559, d5, None),  # 5
        (-11.2545, 0.1207, 1.7859),
        (1.8052, 0.3458, None),
        (-3.2227, 0.1086, 1.60311),
        (1.9118, 0.3803, 1.84666),
        (9.5983, d10, None),  # 10
        (0.0, d11, None),
        (8.0065, 0.4467, 1.65844),
        (-3.2508, 0.0181, None),
        (3.3195, 0.6157, 1.65844),
        (-2.656, 0.1207, 1.84666),  # 15
        (-81.1255, d16, None),
        (-1.9997, 0.1207, 1.51633),
        (11.5917, 0.9102, None),
        (8.9981, 0.4225, 1.65844),
        (-2.6952, 0.0181, None),  # 20
        (2.5713, 0.1207, 1.84666),
        (1.3604, 0.1418, None),
        (2.2585, 0.4587, 1.6968),
        (-7.1526, 0.2414, None),
        (0.0, 0.664, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
