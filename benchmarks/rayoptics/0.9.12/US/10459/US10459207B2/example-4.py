"""Zoom lens, 19 elements, 82 to 390 mm, f/5.05 to 5.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d18, d21, d28, d31
    1: (2.299, 24.152, 7.126, 17.672, 32.546, 67.521303),
    2: (44.305, 13.739, 17.538, 6.713, 31.055, 79.976026),
    3: (64.299, 2.0, 29.278, 2.399, 23.798, 91.542578),
}


def rows(d5, d13, d18, d21, d28, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (227.795, 2.0, 1.883),  # 1
        (84.747, 10.413, 1.49782),
        (-538.594, 0.1, None),
        (82.998, 9.958, 1.49782),
        (-1048.042, d5, None),  # 5
        (170.969, 6.158, 1.801),
        (-66.891, 2.0, 1.603),
        (82.527, 5.163, None),
        (-168.234, 2.0, 1.788),
        (41.763, 3.001, 1.84666),  # 10
        (88.369, 6.493, None),
        (-43.051, 1.8, 1.816),
        (411.913, d13, None),
        (137.043, 4.617, 1.618),
        (-72.111, 0.1, None),  # 15
        (62.009, 2.0, 1.90366),
        (34.15, 6.473, 1.618),
        (-167.969, d18, None),
        (-50.276, 1.5, 1.71999),
        (34.293, 4.0, 1.79504),  # 20
        (221.433, d21, None),
        (0.0, 2.0, None),
        (178.755, 2.0, 1.84666),
        (75.314, 5.063, 1.5168),
        (-50.146, 0.107, None),  # 25
        (72.928, 4.62, 1.51823),
        (-62.568, 2.0, 1.84666),
        (-197.918, d28, None),
        (42.99, 4.937, 1.71736),
        (-55.338, 1.5, 1.83481),  # 30
        (37.334, d31, None),  # 31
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
