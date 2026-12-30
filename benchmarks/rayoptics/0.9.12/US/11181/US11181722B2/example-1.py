"""Projection zoom lens, 21 elements, 28.569 to 36.842 mm, f/2.5 to 2.607. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 30
EPD = 1.0  # no value depends on it

POSITIONS = {  # d16, d18, d23, d30, d42
    1: (9.624, 54.149, 5.349, 64.863, 4.484),
    2: (11.631, 43.093, 14.398, 52.231, 17.117),
    3: (10.151, 34.805, 24.166, 39.296, 30.052),
}


def rows(d16, d18, d23, d30, d42):
    """Surfaces 1 to 48: radius (0 is flat), thickness, index."""
    return [
        (156.745, 8.8, 1.72342),  # 1
        (92.805, 23.918, None),
        (198.196, 7.4, 1.72342),
        (96.138, 36.719, None),
        (188.676, 16.0, 1.834),  # 5
        (-636.148, 7.465, None),
        (144.583, 5.4, 1.7859),
        (65.2, 22.328, None),
        (-887.701, 7.0, 1.54072),
        (-250.936, 3.0, None),  # 10
        (150.918, 4.6, 1.7552),
        (59.803, 29.238, None),
        (111.95, 17.625, 1.51633),
        (-75.115, 0.3, None),
        (-229.097, 3.8, 1.497),  # 15
        (78.639, d16, None),
        (-169.902, 3.2, 1.497),
        (169.902, d18, None),
        (0.0, 15.0, None),
        (362.065, 7.0, 1.51633),  # 20
        (-120.13, 0.3, None),
        (97.241, 5.5, 1.8061),
        (325.567, d23, None),
        (-166.224, 3.2, 1.437),
        (83.459, 12.174, None),  # 25
        (-111.289, 3.2, 1.437),
        (111.289, 4.325, None),
        (112.121, 8.0, 1.53172),
        (-112.121, 10.0, None),
        (0.0, d30, None),  # 30
        (106.816, 8.926, 1.497),
        (-106.816, 8.593, None),
        (-81.444, 2.8, 1.883),
        (120.116, 15.0, None),
        (218.273, 9.018, 1.497),  # 35
        (-126.621, 0.3, None),
        (145.993, 11.968, 1.437),
        (-100.13, 0.6, None),
        (247.968, 3.3, 1.883),
        (67.312, 2.485, None),  # 40
        (71.838, 10.432, 1.437),
        (0.0, d42, None),
        (112.466, 8.834, 1.497),
        (-555.33, 20.0, None),
        (0.0, 116.5, 1.5168),  # 45
        (0.0, 5.0, None),
        (0.0, 3.0, 1.48749),
        (0.0, 0.5, None),  # 48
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
