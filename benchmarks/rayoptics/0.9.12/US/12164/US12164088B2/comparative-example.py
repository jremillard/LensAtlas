"""Projection lens with an image inside, 22 elements, 4.52 mm, f/2.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 34
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-4.62865906, -6.45283428e-05, 3.40524957e-05, -2.07312746e-06, 6.14091276e-08, 3.56663318e-10, -7.76948134e-11, 1.113726e-12, 4.4876835e-14, -1.28181897e-15, -7.20567497e-18, 5.24208452e-19, -2.38897159e-21, -7.544662e-23, 7.13201744e-25),
    2: (-15.4702801, 0.000685389588, -0.000230957812, 5.22696567e-05, -8.24867898e-06, 9.10734774e-07, -7.13711804e-08, 4.05052265e-09, -1.68556841e-10, 5.14836798e-12, -1.14073898e-13, 1.78303191e-15, -1.86263078e-17, 1.16632583e-19, -3.30906503e-22),
    22: (-4.70989034, -0.000959039305, 0.000237762604, -7.45976989e-06, -4.93406099e-06, 9.30981768e-07, -7.44787371e-08, 2.45786675e-09, 2.82295264e-11, -3.46502309e-12, -6.4474948e-14, 1.09663496e-14, -3.70960399e-16, 5.6833261e-18, -3.83055396e-20),
    23: (-3.30676889, -0.00104068422, 0.00030133869, -2.89985235e-05, 1.21095176e-06, 7.64881042e-09, 6.07953679e-10, -3.27397877e-10, 1.17769941e-11, 4.62827847e-13, -1.7312644e-14, -9.23032294e-16, 1.58559778e-17, 1.63006145e-18, -3.95124933e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-96.7641, 3.5294, 1.491),  # 1
    (79.9115, 6.0058, None),
    (55.9605, 2.3107, 1.6968),
    (26.39, 8.5361, None),
    (80.598, 1.6863, 1.90366),  # 5
    (19.2204, 12.3125, None),
    (-44.0849, 1.2508, 1.62041),
    (38.6195, 11.8121, None),
    (-150.445, 1.3272, 1.72047),
    (32.4765, 7.4755, 1.7725),  # 10
    (-83.1399, 15.7084, None),
    (2095.173, 5.1425, 1.60342),
    (-47.141, 0.7768, None),
    (63.8364, 3.3167, 1.65412),
    (342.2908, 41.453, None),  # 15
    (95.2386, 5.1595, 1.497),
    (-90.0052, 0.2638, None),
    (91.7007, 8.9997, 1.58913),
    (-32.8046, 1.463, 1.84666),
    (28.1004, 13.8109, 1.497),  # 20
    (-41.482, 17.5163, None),
    (-21.7075, 3.5294, 1.53158),
    (-17.6471, 0.2647, None),
    (118.1988, 4.7964, 1.80518),
    (-192.1741, 43.2873, None),  # 25
    (-176.4717, 6.4149, 1.80518),
    (-56.6739, 94.1766, None),
    (337.6167, 1.4365, 1.8061),
    (65.3252, 3.9092, None),
    (-92.1428, 2.8625, 1.834),  # 30
    (-49.4759, 2.698, None),
    (39.8955, 6.447, 1.59282),
    (-236.4273, 25.2876, None),
    (0.0, 15.8549, None),
    (-23.9639, 0.9746, 1.76182),  # 35
    (28.8242, 5.4929, 1.497),
    (-31.7664, 0.0256, None),
    (110.0195, 3.5825, 1.497),
    (-50.8919, 12.8285, None),
    (1607.5201, 4.8984, 1.89286),  # 40
    (-40.9461, 15.9053, None),
    (0.0, 22.05, 1.51633),
    (0.0, 0.0, None),  # 43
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
