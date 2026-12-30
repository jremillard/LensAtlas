"""Zoom lens, 14 elements, 1 to 10 mm, f/1.65 to 2.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d19, d29
    1: (0.15, 4.31, 2.05, 0.719611),
    2: (3.31, 1.15, 1.4, 1.367971),
    3: (4.2, 0.26, 2.05, 0.726446),
}


def rows(d5, d13, d19, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (11.304, 0.24, 1.84666),  # 1
        (5.169, 0.95, 1.603112),
        (-33.966, 0.03, None),
        (4.381, 0.56, 1.712995),
        (11.713, d5, None),  # 5
        (6.932, 0.1, 1.882997),
        (1.184, 0.46, None),
        (-2.573, 0.1, 1.882997),
        (5.649, 0.13, None),
        (3.439, 0.42, 1.84666),  # 10
        (-3.091, 0.04, None),
        (-2.453, 0.12, 1.804),
        (-4.999, d13, None),
        (0.0, 0.34, None),
        (6.451, 0.14, 1.603112),  # 15
        (3.203, 0.47, None),
        (4.027, 1.03, 1.60342),
        (-2.134, 0.15, 1.834807),
        (-5.089, d19, None),
        (-4.597, 0.42, 1.51633),  # 20
        (-3.121, 0.03, None),
        (7.105, 0.15, 1.84666),
        (2.504, 0.69, 1.48749),
        (-12.109, 0.03, None),
        (3.316, 0.56, 1.496999),  # 25
        (-35.722, 0.68, None),
        (0.0, 0.51, 1.51633),
        (0.0, 3.22, 1.60342),
        (0.0, d29, None),  # 29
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
