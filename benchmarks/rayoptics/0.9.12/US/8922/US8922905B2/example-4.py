"""Zoom projection lens, 18 elements, 10 to 19 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 0.5  # no value depends on it

POSITIONS = {  # d6, d12, d16, d18, d40
    1: (0.679, 26.8735, 0.4017, 3.3189, -0.000327),
    2: (9.5006, 16.4397, 0.3972, 4.9357, -0.027855),
    3: (13.0978, 11.3786, 0.8418, 5.9551, -0.053918),
}


def rows(d6, d12, d16, d18, d40):
    """Surfaces 1 to 40: radius (0 is flat), thickness, index."""
    return [
        (135.4293, 0.7182, 1.62588),  # 1
        (18.3928, 1.7352, None),
        (20.0717, 4.0069, 1.618),
        (-114.152, 0.0695, None),
        (25.02, 0.954, 1.713),  # 5
        (30.9814, d6, None),
        (30.0024, 0.5792, 1.618),
        (13.9771, 2.6002, None),
        (-96.687, 0.8341, 1.618),
        (12.5347, 0.7996, None),  # 10
        (14.0483, 1.2766, 1.8061),
        (27.1163, d12, None),
        (123.8157, 0.7808, 1.69895),
        (14.9176, 0.3224, None),
        (15.5424, 1.7744, 1.48749),  # 15
        (-31.7723, d16, None),
        (25.1179, 1.6246, 1.7432),
        (-31.1848, d18, None),
        (-28.0919, 0.4022, 1.58144),
        (8.4803, 0.268, None),  # 20
        (8.1644, 1.0227, 1.84666),
        (26.5805, 0.0429, None),
        (0.0, 6.3225, None),
        (15.0072, 0.4025, 1.58144),
        (9.6507, 1.2239, None),  # 25
        (-7.5339, 0.3218, 1.58144),
        (20.5357, 0.3757, None),
        (16.8537, 2.2914, 1.497),
        (-6.2892, 0.0297, None),
        (-6.1928, 0.4022, 1.834),  # 30
        (39.2699, 0.0345, None),
        (45.5112, 2.042, 1.497),
        (-8.8107, 0.0483, None),
        (-176.2569, 1.455, 1.744),
        (-12.7849, 0.0483, None),  # 35
        (15.8635, 1.5318, 1.497),
        (-65.1695, 3.4202, None),
        (0.0, 18.7445, 1.51633),
        (0.0, 0.4827, 1.50847),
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
print(json.dumps(out))
