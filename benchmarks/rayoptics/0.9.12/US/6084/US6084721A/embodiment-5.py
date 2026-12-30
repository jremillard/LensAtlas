"""Zoom lens, 22 elements, 9 to 145.73 mm, f/1.8 to 2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 23
EPD = 0.45  # no value depends on it

POSITIONS = {  # d8, d15, d19, d22, d42
    1: (0.4, 1.01, 46.22, 2.9, 4.690307),
    2: (18.4, 8.28, 19.49, 4.35, 4.694585),
    3: (30.4, 11.79, 3.26, 5.07, 4.701736),
    4: (40.4, 2.01, 3.98, 4.13, 4.697258),
    5: (42.7, 0.42, 5.82, 1.58, 4.683633),
}


def rows(d8, d15, d19, d22, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, index."""
    return [
        (208.097, 2.3, 1.81265),  # 1
        (75.0, 0.05, None),
        (74.739, 13.46, 1.49845),
        (-403.056, 0.2, None),
        (80.48, 8.56, 1.48915),  # 5
        (917.836, 0.2, None),
        (55.296, 7.42, 1.69979),
        (152.708, d8, None),
        (61.947, 0.8, 1.82017),
        (17.608, 3.28, None),  # 10
        (491.589, 0.8, 1.77621),
        (28.667, 5.15, None),
        (-16.292, 0.8, 1.82017),
        (27.557, 4.36, 1.85501),
        (-40.399, d15, None),  # 15
        (-87.567, 2.67, 1.51825),
        (-26.843, 0.83, None),
        (-22.354, 0.8, 1.51977),
        (-35.649, d19, None),
        (-25.182, 0.8, 1.79013),  # 20
        (28.752, 4.28, 1.85501),
        (520.534, d22, None),
        (0.0, 1.4, None),
        (-177.931, 4.18, 1.70557),
        (-33.376, 0.2, None),  # 25
        (39.242, 7.47, 1.48915),
        (-70.57, 0.2, None),
        (64.604, 8.03, 1.48915),
        (-27.609, 1.66, 1.83932),
        (933.598, 15.69, None),  # 30
        (-44.425, 3.04, 1.48915),
        (-27.748, 0.2, None),
        (82.885, 1.4, 1.83945),
        (16.81, 8.25, 1.51977),
        (-167.784, 0.2, None),  # 35
        (45.309, 7.91, 1.52032),
        (-22.312, 1.4, 1.80401),
        (65.977, 0.3, None),
        (41.498, 9.09, 1.51977),
        (-26.211, 3.0, None),  # 40
        (0.0, 55.5, 1.51825),
        (0.0, d42, None),  # 42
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
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
