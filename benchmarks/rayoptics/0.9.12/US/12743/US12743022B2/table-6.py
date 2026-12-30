"""Lithography lens for the i-line, 1:1, large field, design N345a. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.5  # nm
STOP = 15
EPD = 1.0  # no value depends on it
DISTANCE = 75.81  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 2.678285e-07, -4.180387e-11, -3.200353e-15, 7.607847e-19, -3.738705e-23, 6.471811e-28),
    2: (0.0, 3.168599e-07, -3.046929e-11, -4.385053e-15, 9.452445e-19, -6.704496e-23, 1.926133e-27),
    4: (0.0, -1.933666e-07, 3.098033e-11, -4.010763e-15, 3.681612e-19, -1.951021e-23, 4.511682e-28),
    5: (0.0, -3.602011e-07, 4.075956e-11, -1.397169e-15, 1.006822e-19, -4.108267e-23, 3.968684e-27),
    7: (0.0, 1.249264e-07, -1.419538e-11, 8.232973e-16, 3.296397e-20, -1.35125e-23, 1.789603e-27),
    11: (0.0, 4.486274e-08, -1.534573e-12, 4.347996e-16, -4.481159e-20, 1.473479e-24, -3.605964e-30),
    14: (0.0, 4.340755e-08, 1.330151e-12, 3.621365e-17, 1.688777e-21, -8.437869e-26, 2.740874e-30),
    16: (0.0, -4.340755e-08, -1.330151e-12, -3.621365e-17, -1.688777e-21, 8.437869e-26, -2.740874e-30),
    19: (0.0, -4.486274e-08, 1.534573e-12, -4.347996e-16, 4.481159e-20, -1.473479e-24, 3.605964e-30),
    23: (0.0, -1.249264e-07, 1.419538e-11, -8.232973e-16, -3.296397e-20, 1.35125e-23, -1.789603e-27),
    25: (0.0, 3.602011e-07, -4.075956e-11, 1.397169e-15, -1.006822e-19, 4.108267e-23, -3.968684e-27),
    26: (0.0, 1.933666e-07, -3.098033e-11, 4.010763e-15, -3.681612e-19, 1.951021e-23, -4.511682e-28),
    28: (0.0, -3.168599e-07, 3.046929e-11, 4.385053e-15, -9.452445e-19, 6.704496e-23, -1.926133e-27),
    29: (0.0, -2.678285e-07, 4.180387e-11, 3.200353e-15, -7.607847e-19, 3.738705e-23, -6.471811e-28),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-245.191, 20.98, 1.474477),  # 1
    (-139.596, 27.771, None),
    (171.276, 42.632, 1.474477),
    (8532.088, 87.623, None),
    (-196.785, 6.999, 1.474477),  # 5
    (144.025, 71.168, None),
    (276.899, 11.318, 1.474477),
    (358.279, 41.122, None),
    (-102.925, 6.998, 1.619068),
    (1685.182, 4.768, None),  # 10
    (4395.516, 47.601, 1.474477),
    (-168.929, 0.998, None),
    (423.713, 53.723, 1.474477),
    (-161.935, 0.498, None),
    (0.0, 0.498, None),  # 15
    (161.935, 53.723, 1.474477),
    (-423.713, 0.998, None),
    (168.929, 47.601, 1.474477),
    (-4395.516, 4.768, None),
    (-1685.182, 6.998, 1.619068),  # 20
    (102.925, 41.122, None),
    (-358.279, 11.318, 1.474477),
    (-276.899, 71.168, None),
    (-144.025, 6.999, 1.474477),
    (196.785, 87.623, None),  # 25
    (-8532.088, 42.632, 1.474477),
    (-171.276, 27.771, None),
    (139.596, 20.98, 1.474477),
    (245.191, 75.81, None),  # 29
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
