"""Lithography lens with two diffractive surfaces for 157 nm, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.63  # nm
STOP = 32
EPD = 1.0  # no value depends on it
DISTANCE = 55.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 2.06e-07, -1.82e-11, 1.11e-15, -1.68e-19, 3.22e-23, -3.49e-27),
    4: (0.0, 9.47e-08, -1.1e-11, 3.06e-16, 2.46e-20, -2.98e-24, 3.79e-29),
    14: (0.0, -5.61e-08, 7.56e-13, -9.84e-17, -1.87e-21, -2.08e-25, -7.12e-31),
    20: (0.0, 5.14e-08, -3.23e-12, 3.76e-17, 1.16e-20, -9.18e-25, 1.71e-29),
    29: (0.0, 1.5e-11, 7.17e-17, 4.16e-21, 5.28e-27, 0.0, 0.0),
    31: (0.0, -2.1e-08, -1.17e-13, -5.59e-18, 6.37e-22, -1.93e-27, 5.78e-31),
    35: (0.0, 5.16e-12, 7.78e-17, -1.58e-21, -9.48e-26, 0.0, 0.0),
    43: (0.0, -1.66e-09, 3.68e-12, -3.49e-16, 3.61e-20, -3.05e-24, 1.41e-28),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1369.992, 16.233, 1.5593067),  # 1
    (290.313, 21.361, None),
    (-171.363, 15.555, 1.5593067),
    (-3754.999, 7.864, None),
    (-504.939, 49.546, 1.5593067),  # 5
    (-203.373, 2.176, None),
    (34133.009, 33.313, 1.5593067),
    (-210.834, 1.0, None),
    (618.914, 25.606, 1.5593067),
    (-660.786, 1.0, None),  # 10
    (149.583, 29.844, 1.5593067),
    (307.782, 1.0, None),
    (140.106, 29.162, 1.5593067),
    (172.83, 9.848, None),
    (421.804, 23.405, 1.5593067),  # 15
    (103.521, 31.676, None),
    (-260.885, 18.193, 1.5593067),
    (433.853, 80.189, None),
    (-99.106, 30.213, 1.5593067),
    (674.459, 28.426, None),  # 20
    (-124.63, 38.33, 1.5593067),
    (-143.905, 1.0, None),
    (-612.558, 32.321, 1.5593067),
    (-200.0, 1.0, None),
    (1174.146, 41.004, 1.5593067),  # 25
    (-292.606, 1.0, None),
    (0.0, 15.0, 1.5593067),
    (0.0, 0.0, 1001.0),
    (-484309.817, 40.728, None),
    (-2397.653, 20.257, 1.5593067),  # 30
    (360.526, 42.7, None),
    (0.0, 48.118, None),
    (0.0, 13.013, 1.5593067),
    (0.0, 0.0, 1001.0),
    (-659916.992, 16.667, None),  # 35
    (729.16, 29.578, 1.5593067),
    (-729.16, 3.317, None),
    (462.425, 23.973, 1.5593067),
    (14595.759, 1.221, None),
    (315.432, 23.545, 1.5593067),  # 40
    (356.945, 1.0, None),
    (131.719, 43.074, 1.5593067),
    (1380.673, 18.685, None),
    (272.686, 45.834, 1.5593067),
    (0.0, 13.0, None),  # 45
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
