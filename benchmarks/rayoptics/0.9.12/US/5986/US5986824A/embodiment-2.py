"""Lithography lens for 248 nm, NA 0.7, 1/5, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 93.027179  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (923.68847, 32.884158, 1.508379),  # 1
    (-871.82519, 1.776398, None),
    (632.88634, 25.434973, 1.508379),
    (-1288.29011, 4.447108, None),
    (410.82864, 26.476197, 1.508379),  # 5
    (-929.3477, 2.996166, None),
    (410.89235, 25.116886, 1.508379),
    (-782.81214, 1.267534, None),
    (406.23497, 18.0, 1.508379),
    (127.85902, 29.38351, None),  # 10
    (-243.42152, 15.0, 1.508379),
    (169.69809, 29.715261, None),
    (-508.90206, 15.0, 1.508379),
    (235.75989, 31.297688, None),
    (-158.85054, 18.0, 1.508379),  # 15
    (-1060.47496, 11.270207, None),
    (-282.03861, 30.972735, 1.508379),
    (-196.54331, 2.119368, None),
    (-6442.28405, 30.787957, 1.508379),
    (-316.19995, 5.613636, None),  # 20
    (1012.57685, 48.879033, 1.508379),
    (-303.40473, 1.621908, None),
    (745.69984, 37.631034, 1.508379),
    (-509.10262, 1.0, None),
    (313.72364, 25.012254, 1.508379),  # 25
    (848.17044, 1.01441, None),
    (193.27335, 41.293845, 1.508379),
    (344.43306, 6.466632, None),
    (555.26885, 20.0, 1.508379),
    (130.47146, 41.962588, None),  # 30
    (-212.30607, 15.0, 1.508379),
    (207.935, 46.594157, None),
    (-141.71386, 20.0, 1.508379),
    (-1674.51801, 14.041062, None),
    (-455.23762, 50.202048, 1.508379),  # 35
    (-203.65392, 20.36347, None),
    (0.0, 10.000108, None),
    (0.0, 33.13606, 1.508379),
    (-349.42949, 1.0, None),
    (2227.68336, 27.41735, 1.508379),  # 40
    (-603.16014, 1.0, None),
    (395.80099, 25.195047, 1.508379),
    (256.68864, 14.444922, None),
    (400.24129, 48.850312, 1.508379),
    (-482.73107, 1.000123, None),  # 45
    (285.09018, 30.083426, 1.508379),
    (888.29325, 1.000464, None),
    (171.37066, 32.094321, 1.508379),
    (296.5878, 1.011712, None),
    (96.81538, 44.53657, 1.508379),  # 50
    (70.56045, 34.77683, None),
    (223.65924, 25.137915, 1.508379),
    (-1744.71713, 1.021066, None),
    (786.92219, 12.5, 1.508379),
    (71.81958, 1.02313, None),  # 55
    (59.44372, 35.076328, 1.508379),
    (1833.95718, 16.554548, None),  # 57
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
