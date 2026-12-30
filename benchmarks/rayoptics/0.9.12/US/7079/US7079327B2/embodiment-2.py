"""Zoom lens, 15 elements, 12.8 to 761.35 mm, f/3.84 to 7.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.64  # no value depends on it

POSITIONS = {  # d5, d10, d15
    1: (7.56, 213.47, 5.55),
    2: (123.02, 74.65, 28.91),
    3: (151.13, 4.96, 70.49),
}


def rows(d5, d10, d15):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (265.969, 2.5, 1.59551),  # 1
        (105.61, 15.18, 1.497),
        (-1129.443, 0.1, None),
        (119.915, 11.54, 1.43875),
        (726.523, d5, None),  # 5
        (-134.638, 1.5, 1.74949),
        (67.03, 2.77, None),
        (-55.539, 5.02, 1.84665),
        (-20.155, 1.5, 1.755),
        (104.632, d10, None),  # 10
        (104.584, 5.9, 1.755),
        (-119.291, 0.1, None),
        (40.853, 5.24, 1.84665),
        (24.97, 9.36, 1.497),
        (203.202, d15, None),  # 15
        (0.0, 6.91, None),
        (-30.426, 1.2, 1.59551),
        (29.397, 3.43, 1.834),
        (-90.158, 7.39, None),
        (120.892, 1.8, 1.69679),  # 20
        (22.052, 8.0, None),
        (45.268, 3.81, 1.497),
        (-24.182, 0.1, None),
        (-742.863, 1.2, 1.804),
        (14.352, 4.04, 1.58144),  # 25
        (-88.498, 0.0, None),
        (0.0, 4.0, 1.51633),
        (0.0, 32.27, None),  # 28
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
