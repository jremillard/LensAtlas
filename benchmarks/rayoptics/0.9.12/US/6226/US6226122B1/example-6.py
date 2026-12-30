"""Zoom lens, 7 elements, 61.55 to 175.17 mm, f/4.3 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d10, d15, d17
    1: (2.91, 65.47, 10.67, 11.375802),
    2: (28.46, 30.56, 20.03, 11.38009),
    3: (54.01, 1.62, 23.42, 11.380483),
}


def rows(d7, d10, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (112.526, 5.98, 1.51633),  # 1
        (-78.491, 1.9, 1.60342),
        (-348.351, 17.0, None),
        (0.0, 2.0, 1.51633),
        (0.0, 4.0, 1.4165),  # 5
        (0.0, 2.0, 1.51633),
        (0.0, d7, None),
        (-89.765, 1.2, 1.72342),
        (23.994, 4.43, 1.84666),
        (60.816, d10, None),  # 10
        (54.304, 4.05, 1.72342),
        (-214.784, 3.48, None),
        (28.962, 2.0, 1.84666),
        (17.74, 5.69, 1.48749),
        (48.67, d15, None),  # 15
        (0.0, 80.0, 1.56883),
        (0.0, d17, None),  # 17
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
