"""Zoom lens, 13 elements, 25.5 to 125 mm, f/3.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d13, d17, d23
    1: (0.5, 30.83, 4.37, 17.6, 38.82036),
    2: (8.94, 22.56, 0.0, 11.67, 48.98167),
    3: (25.93, 5.72, 3.95, 1.33, 55.25431),
    4: (30.7, 0.78, 0.15, 0.4, 60.47724),
}


def rows(d5, d12, d13, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (272.365, 3.5, 1.762),  # 1
        (49.902, 9.7, 1.673),
        (-348.735, 0.15, None),
        (41.575, 6.0, 1.806),
        (88.688, d5, None),  # 5
        (119.038, 2.0, 1.857),
        (15.309, 8.4, None),
        (-59.323, 2.0, 1.84),
        (85.381, 0.07, None),
        (31.319, 7.7, 1.762),  # 10
        (-25.034, 2.0, 1.697),
        (110.053, d12, None),
        (0.0, d13, None),
        (54.083, 1.2, 1.847),
        (27.576, 0.43, None),  # 15
        (29.89, 3.3, 1.806),
        (-163.62, d17, None),
        (47.088, 2.0, 1.847),
        (20.204, 4.5, 1.65),
        (-192.57, 14.66, None),  # 20
        (253.894, 2.49, 1.79),
        (25.299, 6.1, 1.488),
        (-47.35, d23, None),  # 23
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
