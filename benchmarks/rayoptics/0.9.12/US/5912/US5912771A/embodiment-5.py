"""Zoom lens, 8 elements, 4.61 to 13.2 mm, f/2.2 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.23  # no value depends on it

POSITIONS = {  # d2, d8, d9, d16, d18
    1: (1.74, 8.03, 4.73, 1.5, -0.002937),
    2: (6.3, 3.47, 3.21, 3.02, 0.001604),
    3: (8.58, 1.2, 0.79, 5.44, -0.005376),
}


def rows(d2, d8, d9, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (15.78, 3.08, 1.48749),  # 1
        (168.9, d2, None),
        (14.53, 1.0, 1.804),
        (4.08, 2.07, None),
        (-13.31, 0.9, 1.7725),  # 5
        (35.862, 0.1, None),
        (9.471, 1.55, 1.84666),
        (42.8, d8, None),
        (0.0, d9, None),
        (34.106, 1.68, 1.804),  # 10
        (-13.12, 0.1, None),
        (5.743, 3.54, 1.60311),
        (-8.178, 2.92, 1.84666),
        (4.0, 1.55, None),
        (8.583, 2.32, 1.7552),  # 15
        (-11.891, d16, None),
        (0.0, 3.14, 1.51633),
        (0.0, d18, None),  # 18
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
