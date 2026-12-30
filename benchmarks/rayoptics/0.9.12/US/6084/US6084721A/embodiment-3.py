"""Zoom lens, 23 elements, 9 to 143.5 mm, f/1.8 to 2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 22
EPD = 0.45  # no value depends on it

POSITIONS = {  # d8, d15, d18, d21, d41
    1: (0.21, 0.51, 48.11, 2.9, 4.67186),
    2: (18.21, 9.11, 20.08, 4.33, 4.676003),
    3: (30.21, 14.56, 2.0, 4.96, 4.674352),
    4: (40.01, 3.56, 4.36, 3.81, 4.666454),
    5: (42.26, 0.47, 7.6, 1.41, 4.664672),
}


def rows(d8, d15, d18, d21, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (209.931, 2.3, 1.81265),  # 1
        (75.707, 0.05, None),
        (75.481, 13.95, 1.49845),
        (-447.364, 0.2, None),
        (82.54, 9.07, 1.48915),  # 5
        (1629.257, 0.2, None),
        (55.03, 7.8, 1.69979),
        (151.779, d8, None),
        (71.811, 0.8, 1.82017),
        (17.536, 3.29, None),  # 10
        (302.935, 0.8, 1.77621),
        (32.441, 5.64, None),
        (-16.451, 0.8, 1.82017),
        (29.608, 4.79, 1.85501),
        (-39.282, d15, None),  # 15
        (-71.392, 0.8, 1.51977),
        (104.25, 2.83, 1.51825),
        (-49.612, d18, None),
        (-25.157, 0.8, 1.79013),
        (27.736, 4.49, 1.85501),  # 20
        (507.123, d21, None),
        (0.0, 1.4, None),
        (-163.414, 4.13, 1.70557),
        (-33.824, 0.2, None),
        (38.807, 7.61, 1.48915),  # 25
        (-68.583, 0.2, None),
        (66.349, 7.7, 1.48915),
        (-27.361, 1.66, 1.83932),
        (2623.641, 15.69, None),
        (-44.669, 3.07, 1.48915),  # 30
        (-27.846, 0.2, None),
        (84.193, 1.4, 1.83945),
        (16.963, 8.24, 1.51977),
        (-177.171, 0.2, None),
        (44.535, 8.19, 1.52032),  # 35
        (-22.461, 1.4, 1.80401),
        (65.15, 0.3, None),
        (41.181, 9.02, 1.51977),
        (-26.63, 3.0, None),
        (0.0, 55.5, 1.51825),  # 40
        (0.0, d41, None),  # 41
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
