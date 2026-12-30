"""Immersion lithography system with 2 mirrors in line, 4:1, NA 1.3, seventh example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 41
EPD = 1.0  # no value depends on it
DISTANCE = 35.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    10: (0.0, 3.04e-07, 4.29e-11, -1.17e-14, 4.44e-18, -1.37e-21, 2.64e-25, -4.76e-29, 2.93e-33),
    19: (0.0, -2.32e-08, 2.52e-13, -8.41e-18, -1.26e-20, 4.9e-25, -2.31e-28, 2.58e-32, -2.18e-36),
    21: (-0.418696, 0.0, 6.76e-15, 7.47e-20, -4.44e-24, 8.79e-28, -4.77e-32, 1.37e-36, -1.19e-41),
    22: (-0.381372, 0.0, -3.96e-15, 1.19e-19, -6.18e-23, 5.39e-27, -3.03e-31, 9.32e-36, -1.19e-40),
    26: (0.0, -1.87e-07, -1.36e-11, -1.96e-16, -5.5e-21, 4.78e-24, -9.08e-28, 7.93e-32, -5.07e-36),
    30: (0.0, 1.24e-07, 9.26e-12, 4.76e-16, 1.38e-20, -7.47e-24, 5.98e-28, -7.73e-32, 7.38e-36),
    31: (0.0, -6.86e-08, -4.81e-14, 7.52e-17, -1.74e-20, 8.52e-25, -2.23e-29, -3.06e-33, 1.25e-37),
    37: (0.0, -4.46e-08, -5.47e-13, 5.21e-17, 6.91e-22, -2.4e-26, -2.11e-31, -2.39e-35, 5.01e-40),
    40: (0.0, -2.05e-09, 1.28e-13, 1.78e-17, -6.14e-22, 4.48e-26, -1.55e-30, 1.88e-35, -4.01e-40),
    43: (0.0, -8.05e-08, 5.05e-12, -2.49e-16, 1.14e-20, -3.4e-25, 2.27e-30, 2.38e-34, -5.88e-39),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (251.921115, 26.62683, 1.56038308),  # 1
    (-989.210896, 1.0, None),
    (226.732024, 32.025623, 1.56038308),
    (1085.208221, 1.0, None),
    (128.283517, 22.646566, 1.56038308),  # 5
    (88.961725, 15.545973, None),
    (125.835208, 59.877475, 1.56038308),
    (-376.328333, 1.0, None),
    (291.512418, 41.049599, 1.56038308),
    (-247.107293, 6.176611, None),  # 10
    (152.969724, 21.192151, 1.56038308),
    (228.518434, 5.482582, None),
    (1248.660787, 43.964726, 1.56038308),
    (-152.706184, 12.818026, None),
    (-87.366215, 15.60332, 1.56038308),  # 15
    (-85.682846, 3.636916, None),
    (-86.526213, 23.242695, 1.56038308),
    (-108.668356, 1.0, None),
    (-200.0, 16.671044, 1.56038308),
    (-142.798216, 250.765038, None),  # 20
    (-166.718612, -210.765038, "mirror"),
    (174.284123, 264.180115, "mirror"),
    (285.315103, 27.076989, 1.56038308),
    (1483.882926, 52.740402, None),
    (185.601922, 11.999964, 1.56038308),  # 25
    (111.087869, 22.323131, None),
    (1952.941696, 12.0, 1.56038308),
    (111.206342, 58.54433, None),
    (-126.687949, 9.999452, 1.56038308),
    (-155.19187, 1.0, None),  # 30
    (1585.242523, 54.769473, 1.56038308),
    (-154.387429, 1.0, None),
    (-348.074244, 55.068746, 1.56038308),
    (-243.634705, 1.0, None),
    (-1336.659415, 41.515446, 1.56038308),  # 35
    (-276.658598, 1.0, None),
    (435.341885, 31.595504, 1.56038308),
    (-3129.657481, 1.00012, None),
    (2105.975535, 44.442342, 1.56038308),
    (-300.54242, -13.727335, None),  # 40
    (0.0, 14.727335, None),
    (267.42491, 43.877196, 1.56038308),
    (7074.847026, 1.0, None),
    (96.288803, 41.059596, 1.56038308),
    (228.69124, 1.0, None),  # 45
    (61.190052, 42.233094, 1.56038308),
    (0.0, 3.0, 1.437),  # 47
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
