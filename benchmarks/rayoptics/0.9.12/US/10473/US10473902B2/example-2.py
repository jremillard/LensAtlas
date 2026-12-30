"""Projection zoom lens, 19 elements, 7.73 to 7.79 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.38  # no value depends on it

POSITIONS = {  # d2, d6, d8, d12
    1: (14.406, 26.025, 7.185, 26.06),
    2: (14.911, 26.181, 7.17, 25.414),
    3: (13.727, 25.791, 7.206, 26.952),
}

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-77.405, 0.00419385, 5.22321e-05, 1.45076e-06, -5.43576e-08, 4.30781e-10, 4.66814e-12, -2.49723e-14, -2.75641e-16, -1.29778e-18, -6.71539e-21, 1.66091e-23, 4.29748e-24, 9.03939e-26, -9.43222e-29, 1.05074e-29, 3.09732e-32, 6.19218e-34, 9.50067e-36, 7.54473e-38),
    2: (2.483, 0.00750394, 0.00019526, 1.09379e-07, -1.57442e-08, -2.47333e-10, -1.07173e-11, -1.87615e-13, -2.07013e-15, -6.93276e-18, 4.3203e-19, 1.79224e-20, 4.63223e-22, 9.03874e-24, 1.34181e-25, 7.8171e-28, -5.05347e-29, -3.27901e-30, 0.0, 0.0),
    16: (33.4215, 0.0, 0.0, -5.49797e-06, 0.0, -7.56152e-09, 0.0, -9.56258e-12, 0.0, -2.69353e-14, 0.0, 2.41468e-17, 0.0, 1.0688e-25, 0.0, 5.37538e-22, 0.0, -5.43826e-24, 0.0, 5.14632e-27),
    17: (-0.0433, 0.0, 0.0, 9.05772e-07, 0.0, 3.67947e-09, 0.0, -1.57208e-11, 0.0, 5.66349e-14, 0.0, 3.16674e-17, 0.0, 1.0688e-25, 0.0, 3.50779e-21, 0.0, -2.78766e-23, 0.0, 4.19364e-26),
    24: (4.8438, 0.0, 0.0, 1.50837e-07, 0.0, -2.01031e-09, 0.0, -4.1722e-13, 0.0, 2.54886e-16, 0.0, 9.43242e-20, 0.0, -7.35113e-23, 0.0, 6.93034e-26, 0.0, -7.48293e-29, 0.0, 0.0),
    25: (-2.5574, 0.0, 0.0, 2.7507e-06, 0.0, -3.22244e-09, 0.0, 1.56878e-13, 0.0, 2.92808e-16, 0.0, -5.51063e-21, 0.0, -7.14436e-23, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    28: (-2.142, 0.0, 0.0, 1.30789e-05, 0.0, -7.22757e-09, 0.0, 5.28697e-12, 0.0, -1.73181e-15, 0.0, 4.81888e-20, 0.0, 2.11369e-22, 0.0, -1.85194e-24, 0.0, -1.44804e-27, 0.0, 0.0),
    29: (-0.158, 0.0, 0.0, 1.17925e-05, 0.0, -5.66759e-09, 0.0, 3.67992e-12, 0.0, -8.4082e-16, 0.0, 3.66834e-19, 0.0, 1.31287e-21, 0.0, 2.10745e-24, 0.0, -2.38035e-26, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d6, d8, d12):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (-87.355, 5.486, 1.5094),  # 1
        (104.27, d2, None),
        (59.74, 3.5, 1.83481),
        (28.143, 15.617, None),
        (68.243, 3.37, 1.83481),  # 5
        (25.161, d6, None),
        (-29.135, 3.2, 1.83481),
        (-233.337, d8, None),
        (-102.244, 11.88, 1.85478),
        (-46.086, 1.424, None),  # 10
        (236.848, 10.29, 1.7725),
        (-92.54, d12, None),
        (0.0, 30.0, None),
        (28.521, 10.24, 1.497),
        (-140.597, 1.263, None),  # 15
        (115.593, 2.5, 1.8061),
        (25.36, 2.914, None),
        (34.448, 24.52, 1.437),
        (-25.276, 1.733, None),
        (-26.887, 1.7, 1.90366),  # 20
        (75.059, 0.692, None),
        (66.477, 12.18, 1.437),
        (-34.266, 43.047, None),
        (241.546, 9.66, 1.58573),
        (-75.08, 88.696, None),  # 25
        (223.305, 7.64, 1.92286),
        (-233.194, 79.495, None),
        (48.85, 3.8, 1.51633),
        (33.713, 44.916, None),
        (54.381, 8.33, 1.43875),  # 30
        (-90.118, 19.104, None),
        (90.4, 6.0, 1.43875),
        (-70.269, 0.542, None),
        (-61.383, 1.7, 1.72825),
        (46.915, 2.06, None),  # 35
        (97.503, 4.32, 1.8061),
        (-166.039, 52.767, None),
        (138.202, 5.44, 1.92286),
        (-107.524, 10.0, None),
        (0.0, 40.0, 1.51633),  # 40
        (0.0, 11.276, None),  # 41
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
                coefs=[0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
out["f_rear"] = None  # this program cannot calculate it
print(json.dumps(out))
