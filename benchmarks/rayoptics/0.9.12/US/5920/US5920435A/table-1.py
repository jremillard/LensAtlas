"""Zoom lens, 21 elements, 82.4 to 194 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 1.0  # no value depends on it

POSITIONS = {  # d19, d24, d39
    1: (3.3315, 42.4152, 50.018746),
    2: (14.1165, 32.313, 49.335719),
    3: (22.4546, 3.8086, 69.50062),
}


def rows(d19, d24, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (91.5689, 2.5, 1.86074),  # 1
        (54.6088, 4.4623, None),
        (125.2484, 8.1078, 1.80458),
        (-114.3868, 1.4036, None),
        (-717.9812, 1.8, 1.67025),  # 5
        (64.8899, 11.9531, None),
        (-48.2282, 1.8, 1.713),
        (-181.7976, 0.1, None),
        (132.436, 4.4439, 1.72),
        (959.6726, 2.0, None),  # 10
        (225.8299, 6.6705, 1.80411),
        (-142.4932, 0.1, None),
        (194.7697, 1.8, 1.86074),
        (65.8071, 8.4092, 1.49782),
        (-855.2567, 0.1, None),  # 15
        (64.2082, 7.0404, 1.49782),
        (355.4772, 0.1, None),
        (108.6708, 4.4253, 1.49782),
        (406.2827, d19, None),
        (-182.2134, 1.8, 1.80218),  # 20
        (34.7719, 6.3571, 1.86074),
        (133.7423, 2.8713, None),
        (-137.7067, 1.8, 1.80411),
        (99.1954, d24, None),
        (0.0, 1.0, None),  # 25
        (119.4745, 5.2877, 1.67003),
        (-127.0264, 0.1, None),
        (54.4238, 8.8922, 1.48749),
        (-71.273, 1.8, 1.86074),
        (293.7445, 0.1, None),  # 30
        (30.8625, 9.4426, 1.5168),
        (698.04, 0.1, None),
        (29.5818, 1.8, 1.80411),
        (22.8055, 16.6395, None),
        (332.0543, 3.7213, 1.86074),  # 35
        (-65.3245, 2.664, None),
        (-28.3332, 1.8, 1.80411),
        (28.8409, 5.8422, 1.59507),
        (-168.7423, d39, None),  # 39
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
