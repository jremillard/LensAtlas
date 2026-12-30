"""Relay lens of a lithography illuminator for 157 nm, twice larger. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.6  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 44.1466  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-46.2216, 49.9488, 1.55841),  # 1
    (-82.3304, 0.5706, None),
    (-166.6123, 17.5396, 1.55841),
    (-116.4438, 0.5545, None),
    (-699.5416, 19.822, 1.55841),  # 5
    (-200.1951, 0.8749, None),
    (309.4913, 23.5149, 1.55841),
    (-1273.1979, 57.3418, None),
    (104.5163, 39.8319, 1.55841),
    (80.0414, 163.4516, None),  # 10
    (-205.4711, 39.9773, 1.55841),
    (-152.3686, 187.0236, None),
    (409.6726, 20.2073, 1.55841),
    (293.7478, 49.9905, None),
    (572.9306, 32.3789, 1.55841),  # 15
    (-897.2471, 18.3879, None),
    (334.4892, 45.8774, 1.55841),
    (36393.5512, 357.6868, None),
    (0.0, 1.0, 1.55841),
    (0.0, 30.23891, None),  # 20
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
