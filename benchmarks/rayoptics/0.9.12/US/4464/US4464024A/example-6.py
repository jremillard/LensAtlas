"""Reproduction lens, 5 elements, 1 mm, f/3.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.05  # no value depends on it
DISTANCE = 23.942  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.38588, 0.0786, 1.72),  # 1
    (-15.29955, 0.0433, None),
    (-0.8275, 0.036, 1.72825),
    (0.42136, 0.097, None),
    (-1.11874, 0.1151, 1.6935),  # 5
    (-0.4436, 0.0053, None),
    (0.83289, 0.1236, 1.713),
    (31.48229, 0.1426, None),
    (-2.14226, 0.0493, 1.57501),
    (1.43408, 0.508017, None),  # 10
    (0.0, 0.1162, 1.51633),
    (0.0, 0.0, None),  # 12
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
