"""Zoom lens, 17 elements, 195 to 77.2 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d12, d28
    1: (42.916, 4.213, 1.459, 51.343221),
    2: (26.28, 14.273, 8.035, 51.343176),
    3: (5.05, 39.536, 4.002, 51.343087),
}


def rows(d5, d10, d12, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (95.563, 4.3, 1.51823),  # 1
        (720.269, 0.12, None),
        (105.41, 1.68, 1.7545),
        (45.765, 7.77, 1.61272),
        (1470.976, d5, None),  # 5
        (115.78, 1.2, 1.72),
        (41.103, 5.623, None),
        (-45.187, 1.5, 1.6),
        (42.526, 3.2, 1.78472),
        (220.131, d10, None),  # 10
        (-123.721, 1.5, 1.67),
        (843.056, d12, None),
        (223.538, 2.8, 1.74),
        (-58.573, 0.12, None),
        (62.726, 3.3, 1.51763),  # 15
        (-65.386, 1.95, 1.80518),
        (290.458, 2.8, None),
        (40.612, 5.828, 1.48749),
        (-55.165, 1.523, 1.72342),
        (44.16, 0.351, None),  # 20
        (41.659, 3.99, 1.48749),
        (-111.2, 25.96, None),
        (98.244, 2.5, 1.78472),
        (-1153.801, 1.5, 1.5168),
        (26.452, 22.0, None),  # 25
        (45.668, 4.0, 1.72),
        (2749.518, 1.0, 1.71736),
        (88.147, d28, None),  # 28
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
