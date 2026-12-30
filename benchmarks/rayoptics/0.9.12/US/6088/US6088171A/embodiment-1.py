"""Lithography lens for 193 nm, NA 0.6, 1/4, of quartz and fluorite, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 35
EPD = 1.0  # no value depends on it
DISTANCE = 88.5634  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-291.35363, 73.0, 1.56019),  # 1
    (-275.27636, 0.5, None),
    (480.01519, 24.0, 1.56019),
    (-618.65478, 0.5, None),
    (214.89558, 25.5, 1.56019),  # 5
    (3089.97605, 0.5, None),
    (177.49323, 23.544537, 1.56019),
    (101.56031, 15.912587, None),
    (208.30038, 21.3, 1.56019),
    (-836.08898, 0.5, None),  # 10
    (700.0, 19.095104, 1.56019),
    (108.03348, 23.33846, None),
    (-309.96962, 15.382167, 1.56019),
    (234.69175, 21.216782, None),
    (-162.16136, 15.448042, 1.56019),  # 15
    (956.86947, 60.284514, None),
    (-2137.69687, 26.416153, 1.56019),
    (-188.0, 13.0, None),
    (-131.3, 34.711647, 1.56019),
    (-240.61303, 0.5, None),  # 20
    (-6627.29844, 26.520978, 1.56019),
    (-337.81795, 0.5, None),
    (757.15974, 29.0, 1.56019),
    (-513.0, 0.5, None),
    (403.0, 28.0, 1.56019),  # 25
    (-2209.19099, 0.5, None),
    (217.54212, 41.573943, 1.56019),
    (-3600.0, 0.5, None),
    (-3788.06971, 30.453059, 1.56019),
    (154.05985, 11.66923, None),  # 30
    (258.71144, 16.443006, 1.56019),
    (152.03153, 35.149248, None),
    (-215.38561, 14.321328, 1.56019),
    (367.44653, 28.0, None),
    (0.0, 25.342046, None),  # 35
    (-150.70652, 13.629325, 1.56019),
    (8355.7826, 0.5, None),
    (4600.0, 32.0, 1.50138),
    (-176.6999, 0.5, None),
    (-2887.58688, 21.0, 1.56019),  # 40
    (-338.62181, 0.5, None),
    (419.3256, 38.720628, 1.50138),
    (-342.21997, 9.017132, None),
    (-233.57362, 21.0, 1.56019),
    (-1103.12332, 0.5, None),  # 45
    (520.0, 26.0, 1.50138),
    (-1118.98353, 0.5, None),
    (395.37562, 27.5, 1.56019),
    (-2538.47741, 0.5, None),
    (262.51253, 27.5, 1.50138),  # 50
    (1300.0, 0.5, None),
    (133.90538, 42.963984, 1.50138),
    (864.11488, 1.158603, None),
    (1228.6968, 21.100763, 1.56019),
    (95.9762, 6.365035, None),  # 55
    (108.11671, 39.251047, 1.50138),
    (-3500.0, 0.53042, None),
    (-2962.27096, 63.550033, 1.56019),
    (510.49529, 14.426921, None),  # 59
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
