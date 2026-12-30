"""Zoom lens, 23 elements, 9 to 144.31 mm, f/1.8 to 2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 22
EPD = 0.45  # no value depends on it

POSITIONS = {  # d8, d15, d18, d21, d41
    1: (0.27, 1.87, 45.63, 2.9, 4.675384),
    2: (18.27, 10.13, 18.06, 4.2, 4.690772),
    3: (30.27, 14.02, 1.59, 4.79, 4.673709),
    4: (40.27, 2.64, 3.75, 4.02, 4.667829),
    5: (42.57, 0.69, 5.89, 1.52, 4.677052),
}


def rows(d8, d15, d18, d21, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (205.096, 2.3, 1.81265),  # 1
        (74.828, 0.05, None),
        (74.636, 13.37, 1.49845),
        (-452.184, 0.2, None),
        (82.681, 8.54, 1.48915),  # 5
        (1153.423, 0.2, None),
        (55.035, 7.66, 1.69979),
        (155.632, d8, None),
        (70.745, 0.8, 1.82017),
        (17.254, 3.3, None),  # 10
        (246.034, 0.8, 1.77621),
        (31.499, 5.83, None),
        (-16.015, 0.8, 1.82017),
        (28.5, 4.37, 1.85501),
        (-39.582, d15, None),  # 15
        (-96.838, 2.8, 1.51825),
        (-23.85, 0.8, 1.57366),
        (-45.8, d18, None),
        (-25.208, 0.8, 1.79013),
        (27.711, 4.47, 1.85501),  # 20
        (489.301, d21, None),
        (0.0, 1.4, None),
        (-161.82, 4.2, 1.70557),
        (-33.366, 0.2, None),
        (39.003, 7.51, 1.48915),  # 25
        (-69.068, 0.2, None),
        (66.822, 7.5, 1.48915),
        (-27.452, 1.66, 1.83932),
        (1612.6, 15.69, None),
        (-45.956, 3.05, 1.48915),  # 30
        (-28.013, 0.2, None),
        (84.93, 1.4, 1.83945),
        (16.94, 8.25, 1.51977),
        (-184.267, 0.2, None),
        (44.265, 8.25, 1.52032),  # 35
        (-22.509, 1.4, 1.80401),
        (65.48, 0.3, None),
        (41.455, 8.96, 1.51977),
        (-26.484, 3.0, None),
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
