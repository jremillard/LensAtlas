"""Lithography lens with four mirrors on one axis for 157 nm, 5 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.0  # nm
STOP = 17
EPD = 1.0  # no value depends on it
DISTANCE = 50.267  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.950479e-08, -1.556107e-12, 1.719144e-17, 2.105431e-21),
    3: (0.0, -5.113917e-09, -2.873876e-12, 2.602766e-17, 6.788996e-20),
    5: (0.7999895, -1.716298e-09, -1.163867e-12, 2.214635e-18, 2.170496e-20),
    7: (0.0, -5.113917e-09, -2.873876e-12, 2.602766e-17, 6.788996e-20),
    8: (5.0, 3.994191e-09, -6.866541e-14, -1.799842e-18, -3.213142e-23),
    9: (0.0, -4.745677e-09, 9.727308e-15, -1.32301e-19, 1.552321e-24),
    11: (-0.3742879, -9.987061e-11, -8.267759e-16, 2.319422e-20, -3.735582e-26),
    12: (0.0, 1.25624e-08, 2.224328e-12, -1.743188e-15, 1.674418e-19),
    14: (3.92273, -2.955486e-08, -3.015675e-13, -1.303534e-15, 8.709164e-20),
    16: (0.0, 1.25624e-08, 2.224328e-12, -1.743188e-15, 1.674418e-19),
    20: (0.0, -4.228533e-08, -1.756337e-12, -1.341137e-16, -8.21653e-21),
    22: (0.0, 1.397442e-08, -6.652675e-13, 1.180182e-16, 1.951605e-20),
    25: (0.0, 4.243718e-08, 1.00814e-11, -5.060486e-16, -5.298502e-20),
    26: (0.0, -1.15271e-07, 4.63312e-12, -7.18429e-16, -1.928268e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (282.936, 21.255, 1.56),  # 1
    (3684.211, 449.103, None),
    (-267.457, 15.0, 1.56),
    (-1371.221, 5.446, None),
    (-321.384, -5.446, "mirror"),  # 5
    (-1371.221, -15.0, 1.56),
    (-267.457, -338.525, None),
    (-1540.132, 368.971, "mirror"),
    (440.699, 35.89, 1.56),
    (-1887.67, 362.966, None),  # 10
    (-922.802, -332.666, "mirror"),
    (8422.125, -15.0, 1.56),
    (-462.452, -5.3, None),
    (-1026.228, 5.27, "mirror"),
    (-462.452, 15.0, 1.56),  # 15
    (8422.125, 268.193, None),
    (0.0, 64.503, None),
    (237.89, 23.809, 1.56),
    (2990.697, 12.038, None),
    (135.928, 34.579, 1.56),  # 20
    (622.051, 3.846, None),
    (144.391, 38.185, 1.56),
    (205.17, 2.454, None),
    (114.728, 15.0, 1.56),
    (72.687, 9.881, None),  # 25
    (78.971, 64.113, 1.56),
    (2179.982, 36.0, None),  # 27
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
