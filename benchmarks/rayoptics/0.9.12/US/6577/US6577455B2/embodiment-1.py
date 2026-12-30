"""Projection television lens with field lens, 13.5 mm F/2.4, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.68  # no value depends on it
DISTANCE = 1118.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (66.55664, 1.39602, 1.7552),  # 1
    (48.17361, 9.819651, None),
    (64.88495, 1.225052, 1.78472),
    (46.04444, 11.56983, None),
    (85.12604, 11.63982, 1.78472),  # 5
    (-433.142, 3.959718, None),
    (74.70599, 6.875928, 1.61272),
    (24.71763, 14.08488, None),
    (-65.09552, 1.199965, 1.56384),
    (39.22473, 18.55041, None),  # 10
    (201.802, 10.03459, 1.607379),
    (-37.31416, 1.15046, None),
    (1414.075, 3.459921, 1.5938),
    (25.24892, 26.55668, None),
    (50.76836, 8.201274, 1.7225),  # 15
    (-296.2097, 6.813572, None),
    (-49.5808, 24.36209, 1.56883),
    (-43.72033, 7.288297, None),
    (-66.22138, 6.101627, 1.805177),
    (40.37864, 5.084779, 1.511121),  # 20
    (-47.05701, 0.3888299, None),
    (-150.0719, 1.284551, 1.61293),
    (-98.51202, 1.811819, None),
    (61.11409, 18.39878, 1.743997),
    (-226.3197, 50.00001, None),  # 25
    (23.8, 5.0, 1.43875),
    (0.0, 4.571828, None),  # 27
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["f_front"] = focal_length(build(ROWS[0:25]))
print(json.dumps(out))
