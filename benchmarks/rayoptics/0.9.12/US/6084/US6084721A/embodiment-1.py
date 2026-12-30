"""Zoom lens, 21 elements, 9 to 145.11 mm, f/1.8 to 2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 21
EPD = 0.45  # no value depends on it

POSITIONS = {  # d8, d15, d17, d20, d40
    1: (0.73, 1.1, 45.94, 2.9, 4.674384),
    2: (18.73, 7.31, 20.61, 4.03, 4.658796),
    3: (30.73, 11.48, 4.32, 4.14, 4.672657),
    4: (41.03, 3.35, 2.48, 3.81, 4.674867),
    5: (43.43, 0.35, 5.31, 1.59, 4.673956),
}


def rows(d8, d15, d17, d20, d40):
    """Surfaces 1 to 40: radius (0 is flat), thickness, index."""
    return [
        (217.118, 2.3, 1.81265),  # 1
        (75.931, 0.07, None),
        (75.717, 12.2, 1.49845),
        (-393.111, 0.2, None),
        (81.608, 7.96, 1.48915),  # 5
        (1191.271, 0.2, None),
        (54.094, 7.0, 1.69979),
        (143.842, d8, None),
        (57.274, 0.8, 1.82017),
        (15.784, 3.71, None),  # 10
        (1615.831, 0.8, 1.77621),
        (32.274, 5.23, None),
        (-14.536, 0.8, 1.82017),
        (33.139, 4.02, 1.85501),
        (-36.649, d15, None),  # 15
        (-137.078, 2.08, 1.51825),
        (-37.746, d17, None),
        (-25.588, 0.8, 1.79013),
        (26.189, 4.34, 1.85501),
        (369.911, d20, None),  # 20
        (0.0, 1.4, None),
        (-238.533, 4.4, 1.70557),
        (-32.465, 0.2, None),
        (49.261, 6.04, 1.48915),
        (-66.591, 0.2, None),  # 25
        (77.972, 7.28, 1.48915),
        (-26.079, 1.66, 1.83932),
        (-439.655, 15.69, None),
        (-60.927, 3.5, 1.48915),
        (-29.701, 0.2, None),  # 30
        (91.216, 1.4, 1.81077),
        (17.038, 8.48, 1.51977),
        (-152.754, 0.2, None),
        (53.396, 7.81, 1.52032),
        (-22.534, 1.4, 1.80401),  # 35
        (56.305, 0.3, None),
        (40.353, 8.36, 1.51977),
        (-25.328, 3.0, None),
        (0.0, 55.5, 1.51825),
        (0.0, d40, None),  # 40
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
