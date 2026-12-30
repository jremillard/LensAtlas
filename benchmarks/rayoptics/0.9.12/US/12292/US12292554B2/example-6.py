"""Zoom lens, 18 elements, 15.511 to 212.066 mm, f/2.48 to 3.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.78  # no value depends on it

POSITIONS = {  # object distance, d6, d8, d15, d26, d31
    1: (1e10, 1.283, 1.513, 88.027, 25.393, 1.548),
    2: (1e10, 16.319, 70.419, 4.085, 23.201, 3.74),
    3: (1568.312, 16.319, 70.419, 4.085, 9.357, 17.584),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    30: (0.0, -6.4662618e-07, 2.6014178e-10, -7.3192615e-10, 1.0736104e-11, -4.8151386e-13, -3.9200977e-14, -1.2274151e-15, -2.9517296e-17, 1.6938506e-18, 9.3661957e-21, -6.5438527e-21, 1.4042391e-22, -1.5024243e-23, 2.7112441e-26, 8.1590771e-26, -1.9656854e-27, -4.357194e-29),
    31: (0.0, 2.3768924e-07, 2.025099e-09, -7.9116108e-10, 5.5803242e-12, -3.4033612e-14, -4.6215246e-14, -5.177612e-16, -5.8551233e-17, 5.3142771e-19, -8.1036004e-20, 2.2191938e-21, 1.5447667e-22, 8.1887037e-25, -4.1416918e-25, -7.2975187e-27, 1.3558746e-27, -5.369619e-29),
}  # fmt: skip


def rows(d6, d8, d15, d26, d31):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (192.31394, 3.0, 1.92205),  # 1
        (107.05086, 1.682, None),
        (107.05086, 9.89, 1.43875),
        (792.14037, 0.2, None),
        (146.81144, 6.75, 1.74602),  # 5
        (705.44701, d6, None),
        (79.63596, 7.513, 1.55032),
        (292.13211, d8, None),
        (204.98728, 1.682, 1.95266),
        (22.47554, 12.509, None),  # 10
        (-101.93005, 5.322, 1.94595),
        (-30.84394, 1.631, 1.90047),
        (67.56456, 0.12, None),
        (42.01885, 4.578, 1.7963),
        (283.56783, d15, None),  # 15
        (0.0, 9.671, None),
        (75.63268, 4.548, 1.85001),
        (-108.35267, 1.862, None),
        (-46.64287, 3.364, 1.73732),
        (49.03088, 4.774, None),  # 20
        (127.12893, 8.391, 1.52739),
        (-78.19098, 0.441, None),
        (83.46802, 7.139, 1.54329),
        (-45.1052, 1.165, None),
        (-129.16164, 6.187, 1.79999),  # 25
        (76.38443, d26, None),
        (215.76509, 8.472, 1.52739),
        (-35.09158, 1.349, 1.84943),
        (-75.98436, 0.202, None),
        (88.15752, 7.75, 1.58313),  # 30
        (-72.33137, d31, None),
        (-66.79491, 2.533, 1.79987),
        (75.63543, 8.351, 1.55339),
        (-48.18918, 0.2, None),
        (0.0, 1.0, 1.51633),  # 35
        (0.0, 10.0, None),
        (0.0, 63.0, 1.60863),
        (0.0, 8.5, 1.51633),
        (0.0, 17.508, None),  # 39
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
