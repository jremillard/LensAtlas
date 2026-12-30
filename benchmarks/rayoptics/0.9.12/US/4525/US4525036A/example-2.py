"""Zoom lens, 14 elements, 1 to 5.95 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d28
    1: (0.112, 3.008, 0.391, 0.040084),
    2: (2.066, 0.771, 0.674, 0.040685),
    3: (2.9, 0.263, 0.348, 0.042474),
}


def rows(d5, d10, d12, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (11.064, 0.23, 1.80518),  # 1
        (4.384, 0.888, 1.51633),
        (-10.574, 0.008, None),
        (3.836, 0.532, 1.62299),
        (16.727, d5, None),  # 5
        (15.333, 0.106, 1.7725),
        (1.61, 0.39, None),
        (-2.076, 0.097, 1.6968),
        (1.933, 0.293, 1.84666),
        (-116.818, d10, None),  # 10
        (-2.371, 0.097, 1.6968),
        (-21.393, d12, None),
        (14.181, 0.408, 1.6968),
        (-2.342, 0.097, None),
        (3.211, 0.328, 1.60311),  # 15
        (-11.824, 0.17, None),
        (-2.411, 0.113, 1.80518),
        (-5.26, 0.012, None),
        (1.776, 0.488, 1.60311),
        (-41.262, 0.876, None),  # 20
        (-23.017, 0.071, 1.80518),
        (0.986, 0.484, None),
        (10.254, 0.177, 1.51633),
        (-2.493, 0.012, None),
        (1.32, 0.417, 1.51633),  # 25
        (-5.847, 0.674, None),
        (0.0, 0.532, 1.51633),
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
