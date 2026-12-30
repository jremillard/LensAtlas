"""Zoom lens, 13 elements, 1 to 5.7 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d27
    1: (0.17, 2.54, 0.14, 0.754189),
    2: (1.75, 0.58, 0.52, 0.751697),
    3: (2.37, 0.28, 0.2, 0.757118),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (9.212, 0.159, 1.80518),  # 1
        (3.732, 0.722, 1.51633),
        (-8.793, 0.027, None),
        (2.935, 0.43, 1.62299),
        (9.844, d5, None),  # 5
        (11.124, 0.111, 1.6968),
        (1.186, 0.339, None),
        (-1.621, 0.111, 1.6968),
        (1.622, 0.305, 1.84666),
        (0.0, d10, None),  # 10
        (-2.618, 0.111, 1.6968),
        (-18.819, d12, None),
        (6.635, 0.305, 1.65844),
        (-2.685, 0.458, None),
        (0.0, 0.25, None),  # 15
        (2.86, 0.333, 1.71999),
        (-10.778, 0.136, None),
        (-1.95, 0.111, 1.80518),
        (0.0, 0.139, None),
        (3.6, 0.347, 1.67003),  # 20
        (-3.6, 0.746, None),
        (1.688, 0.111, 1.80518),
        (1.13, 0.103, None),
        (2.159, 0.319, 1.51633),
        (-3.907, 0.75, None),  # 25
        (0.0, 0.639, 1.51633),
        (0.0, d27, None),  # 27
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
