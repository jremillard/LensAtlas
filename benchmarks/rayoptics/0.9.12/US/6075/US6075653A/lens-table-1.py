"""Zoom projection lens, 11 elements, 48.1 to 72 mm, f/2.3 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d13, d22
    1: (11.776, 15.949, 10.621, 17.474091),
    2: (6.186, 24.245, 7.916, 17.715171),
    3: (2.4, 33.206, 2.741, 17.337429),
}


def rows(d4, d10, d13, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (88.265, 2.0, 1.5168),  # 1
        (31.767, 15.6, None),
        (-52.063, 2.0, 1.48749),
        (90.295, d4, None),
        (92.38, 5.7, 1.7725),  # 5
        (-91.408, 0.2, None),
        (58.922, 7.9, 1.7725),
        (-44.426, 2.0, 1.84666),
        (-131.248, 0.2, None),
        (0.0, d10, None),  # 10
        (-46.807, 2.0, 1.7995),
        (24.004, 6.7, 1.80518),
        (134.282, d13, None),
        (-165.57, 2.0, 1.84666),
        (46.19, 11.6, 1.48749),  # 15
        (-43.896, 4.5, None),
        (-1183.466, 6.0, 1.62299),
        (-85.67, 0.2, None),
        (66.409, 10.1, 1.62299),
        (-234.45, 0.0, None),  # 20
        (0.0, 44.0, 1.5168),
        (0.0, d22, None),  # 22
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
