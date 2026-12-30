"""Zoom lens, 21 elements, 11.28 to 169.22 mm, f/1.6 to 1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 0.56  # no value depends on it

POSITIONS = {  # d8, d15, d22, d39
    1: (8.49, 110.05, 2.05, 6.010169),
    2: (55.79, 48.77, 16.03, 6.01319),
    3: (78.03, 2.07, 40.49, 6.037729),
}


def rows(d8, d15, d22, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (3554.41, 3.09, 1.874),  # 1
        (152.88, 1.57, None),
        (172.06, 15.39, 1.43875),
        (-278.47, 14.04, None),
        (160.87, 13.76, 1.497),  # 5
        (-336.03, 0.21, None),
        (86.37, 11.25, 1.51633),
        (225.21, d8, None),
        (70.95, 1.65, 1.7725),
        (29.2, 6.76, None),  # 10
        (-2104.5, 1.51, 1.7725),
        (59.82, 8.57, None),
        (-32.42, 1.51, 1.7725),
        (345.76, 4.32, 1.92286),
        (-65.28, d15, None),  # 15
        (-535.12, 6.13, 1.48749),
        (-50.92, 0.21, None),
        (263.61, 8.55, 1.64),
        (-47.42, 1.65, 1.80518),
        (-147.42, 0.21, None),  # 20
        (53.82, 7.03, 1.48749),
        (-646.25, d22, None),
        (0.0, 4.1, None),
        (-34.54, 0.96, 1.6516),
        (24.78, 3.36, 1.69895),  # 25
        (49.32, 6.58, None),
        (-29.97, 1.03, 1.64),
        (-2416.74, 6.0, 1.68893),
        (-27.45, 23.38, None),
        (101.35, 8.48, 1.48749),  # 30
        (-28.6, 1.51, 1.7552),
        (-38.07, 0.14, None),
        (175.76, 1.31, 1.7552),
        (27.12, 6.72, 1.51118),
        (-276.56, 0.76, None),  # 35
        (43.76, 3.99, 1.48749),
        (0.0, 5.7, None),
        (0.0, 47.57, 1.51633),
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
