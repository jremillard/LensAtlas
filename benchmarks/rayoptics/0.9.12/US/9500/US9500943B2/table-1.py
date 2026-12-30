"""Immersion lithography system with 2 mirrors, 4:1, NA 1.04, first example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.306  # nm
STOP = 33
EPD = 1.0  # no value depends on it
DISTANCE = 70.25543  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -8.63025e-09, 2.90424e-13, 5.43348e-17, 1.65523e-21, 8.78237e-26, 6.5336e-30),
    5: (0.0, 7.6659e-09, 6.0992e-13, -6.5366e-17, 2.44925e-20, -3.14967e-24, 2.21672e-28),
    9: (0.0, 7.6659e-09, 6.0992e-13, -6.5366e-17, 2.44925e-20, -3.14967e-24, 2.21672e-28),
    16: (0.0, -3.79715e-08, 2.19518e-12, -9.40364e-17, 3.33573e-21, -7.42012e-26, 1.05652e-30),
    17: (0.0, -6.69596e-08, 1.67561e-12, -6.18763e-17, 2.65428e-21, -4.09555e-26, 3.25841e-31),
    21: (0.0, -8.68772e-08, -1.30306e-12, -2.65902e-17, -6.5683e-21, 3.6698e-25, -5.05595e-29),
    25: (0.0, -1.54049e-08, 7.71505e-14, 1.7576e-18, 1.71383e-23, 5.04584e-29, 2.08622e-32),
    39: (0.0, -3.91974e-11, 5.90682e-14, 2.85949e-18, -1.01828e-22, 2.26543e-27, -1.90645e-32),
    43: (0.0, 8.33324e-08, 1.42277e-11, -1.13452e-15, 1.18459e-18, -2.83937e-22, 5.01735e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (444.281, 45.45677, 1.5603261),  # 1
    (-192.24078, 1.0, None),
    (471.20391, 35.53423, 1.5603261),
    (-254.24538, 122.19951, None),
    (-159.65514, 13.0, 1.5603261),  # 5
    (-562.86259, 9.00564, None),
    (-206.23868, -9.00564, "mirror"),
    (-562.86259, -13.0, 1.5603261),
    (-159.65514, -107.19951, None),
    (3162.83419, 144.20515, "mirror"),  # 10
    (-389.01215, 43.15699, 1.5603261),
    (-198.92113, 1.0, None),
    (3915.27567, 42.01089, 1.5603261),
    (-432.52137, 1.0, None),
    (203.16777, 62.58039, 1.5603261),  # 15
    (515.92133, 18.52516, None),
    (356.67027, 20.0, 1.5603261),
    (269.51733, 285.26014, None),
    (665.61079, 35.16606, 1.5603261),
    (240.55938, 32.43496, None),  # 20
    (-307.83344, 15.0, 1.5603261),
    (258.17867, 58.24284, None),
    (-1143.34122, 51.43638, 1.5603261),
    (-236.25969, 6.67292, None),
    (1067.55487, 15.0, 1.5603261),  # 25
    (504.02619, 18.88857, None),
    (4056.97655, 54.00381, 1.5603261),
    (-283.0436, 1.0, None),
    (772.31002, 28.96307, 1.5603261),
    (-8599.87899, 1.0, None),  # 30
    (667.92225, 52.94747, 1.5603261),
    (36408.68946, 2.30202, None),
    (0.0, 42.27703, None),
    (-2053.34123, 30.0, 1.5603261),
    (-514.67146, 1.0, None),  # 35
    (1530.45141, 39.99974, 1.5603261),
    (-540.23726, 1.0, None),
    (370.56341, 36.15464, 1.5603261),
    (12719.40982, 1.0, None),
    (118.92655, 41.83608, 1.5603261),  # 40
    (190.40194, 1.0, None),
    (151.52892, 52.42553, 1.5603261),
    (108.67474, 1.12668, None),
    (91.54078, 35.50067, 1.5603261),
    (0.0, 6.0, 1.47),  # 45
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
out["bf"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
