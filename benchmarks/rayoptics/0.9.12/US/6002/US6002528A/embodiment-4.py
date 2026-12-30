"""Zoom lens, 20 elements, 1 to 19.5 mm, f/1.85 to 2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 19
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d15, d18, d39
    1: (0.07, 5.66, 0.54, 1.032276),
    2: (3.79, 1.41, 1.07, 1.034126),
    3: (5.48, 0.66, 0.12, 1.024674),
}


def rows(d7, d15, d18, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (34.987, 0.23, 1.81265),  # 1
        (9.229, 1.11, 1.48915),
        (-43.027, 0.81, None),
        (10.232, 0.77, 1.59446),
        (-239.6, 0.02, None),  # 5
        (6.394, 0.69, 1.65425),
        (16.227, d7, None),
        (13.666, 0.08, 1.88814),
        (1.79, 0.5, None),
        (-4.884, 0.07, 1.82017),  # 10
        (3.329, 0.21, None),
        (3.029, 0.55, 1.81264),
        (-3.061, 0.04, None),
        (-2.652, 0.07, 1.79196),
        (18.278, d15, None),  # 15
        (-3.054, 0.08, 1.74679),
        (3.855, 0.37, 1.85501),
        (42.16, d18, None),
        (0.0, 0.19, None),
        (0.0, 0.38, 1.72793),  # 20
        (-4.964, 0.02, None),
        (17.349, 0.4, 1.51314),
        (-6.835, 0.02, None),
        (4.386, 0.86, 1.48915),
        (-3.578, 0.17, 1.83932),  # 25
        (18.414, 2.32, None),
        (12.129, 0.65, 1.50349),
        (-4.71, 0.02, None),
        (8.494, 0.15, 1.83932),
        (2.185, 0.75, 1.50349),  # 30
        (33.862, 0.02, None),
        (6.432, 0.8, 1.51825),
        (-2.576, 0.15, 1.80811),
        (11.174, 0.03, None),
        (4.646, 0.71, 1.50349),  # 35
        (-3.913, 0.53, None),
        (0.0, 3.16, 1.60718),
        (0.0, 1.71, 1.51825),
        (0.0, d39, None),  # 39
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
