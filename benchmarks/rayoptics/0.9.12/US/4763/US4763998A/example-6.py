"""Zoom lens, 13 elements, 1 to 5.52 mm, f/1.4 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d26
    1: (0.1181, 2.6191, 1.2408, 0.4, 0.857545),
    2: (1.4339, 1.3033, 0.6733, 0.9675, 0.85758),
    3: (2.01, 0.7273, 0.0979, 1.5429, 0.8575),
}


def rows(d5, d10, d11, d16, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (5.4504, 0.2895, 1.7725),  # 1
        (10.8059, 0.0158, None),
        (4.895, 0.1895, 1.80518),
        (2.2143, 0.5263, 1.7725),
        (26.9677, d5, None),  # 5
        (-7.8906, 0.1053, 1.7859),
        (1.6429, 0.2794, None),
        (-2.8976, 0.0947, 1.60311),
        (1.6441, 0.3316, 1.84666),
        (7.6211, d10, None),  # 10
        (0.0, d11, None),
        (8.4797, 0.3895, 1.65844),
        (-2.8606, 0.0158, None),
        (2.6423, 0.5368, 1.65844),
        (-2.5323, 0.1053, 1.84666),  # 15
        (1449.2905, d16, None),
        (-1.9317, 0.1053, 1.51633),
        (9.4622, 0.7647, None),
        (63.0253, 0.3684, 1.65844),
        (-2.2605, 0.0158, None),  # 20
        (2.3409, 0.1053, 1.84666),
        (1.2711, 0.1499, None),
        (2.4216, 0.4, 1.6968),
        (-5.2788, 0.2105, None),
        (0.0, 0.5789, 1.51633),  # 25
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
