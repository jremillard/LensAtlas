"""Zoom lens, 12 elements, 35.97 to 132 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d13, d21
    1: (1.47, 34.35, 5.8, 42.258452),
    2: (14.79, 26.72, 3.35, 46.566713),
    3: (28.04, 15.52, 1.08, 55.225405),
    4: (33.34, 10.41, 0.39, 59.892159),
    5: (45.64, 4.34, 1.59, 56.079683),
}


def rows(d5, d11, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (115.0, 1.8, 1.84666),  # 1
        (67.312, 8.2, 1.618),
        (388.0, 0.1, None),
        (75.596, 6.22, 1.67),
        (325.5, d5, None),  # 5
        (1370.0, 1.11, 1.741),
        (20.382, 6.16, None),
        (-108.316, 1.0, 1.64328),
        (49.832, 2.39, None),
        (35.571, 3.28, 1.84666),  # 10
        (126.0, d11, None),
        (104.599, 2.31, 1.7725),
        (-225.0, d13, None),
        (20.5, 8.07, 1.54072),
        (-45.3, 1.21, 1.80518),  # 15
        (60.078, 11.01, None),
        (56.85, 2.1, 1.84666),
        (25.92, 5.63, 1.66446),
        (-28.75, 3.37, None),
        (-16.827, 1.2, 1.883),  # 20
        (-39.006, d21, None),  # 21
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
