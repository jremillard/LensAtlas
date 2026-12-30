"""Microscope for two magnifications at once, the low one, 1.1x, NA 0.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 1.0  # no value depends on it
DISTANCE = 32.53  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-3091.4265, 7.0, 1.883),  # 1
    (-36.2706, 1.1591, None),
    (175.0, 3.875, 1.74),
    (29.4149, 9.5, 1.456),
    (-69.206, 0.75, None),  # 5
    (130.0, 9.7, 1.456),
    (-37.6007, 3.875, 1.74),
    (-150.0, 0.765, None),
    (21.9699, 21.8609, 1.497),
    (-34.3172, 4.25, 1.6445),  # 10
    (14.1316, 5.8713, None),
    (20.7081, 8.85, 1.80518),
    (-99.8331, 2.5, 1.66998),
    (22.0184, 110.0, None),
    (0.0, 10.0, 1.57133),  # 15
    (-134.371, 2.0, None),
    (75.332, 14.0, 1.6935),
    (-96.6849, 8.5, 1.80518),
    (532.9434, 74.015, None),
    (0.0, 30.7839, None),  # 20
    (-44.5487, 6.5, 1.7865),
    (0.0, 10.2, 1.80518),
    (-54.1067, 173.6988, None),
    (0.0, 20.0, None),
    (-18.8543, 3.0, 1.7552),  # 25
    (1806.6668, 11.0, 1.456),
    (-26.7759, 1.0, None),
    (-202.5286, 7.0, 1.6935),
    (-39.6074, 1.0, None),
    (126.4046, 9.0, 1.834),  # 30
    (-236.7358, 86.813, None),  # 31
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
