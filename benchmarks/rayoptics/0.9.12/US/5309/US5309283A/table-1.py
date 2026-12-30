"""Projection lens for a television tube, 117.8 mm, F/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d15
    1: (2254.394, 3.445, 44.246),
    2: (2988.263, 3.696, 42.918),
    3: (4455.025, 3.986, 41.624),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -9.5782e-07, -2.6543e-10, 1.144e-13, -2.5396e-17, 4.1825e-21, -8.7871e-25),
    4: (0.0, -1.4291e-06, 1.7731e-11, 1.2522e-14, 4.6265e-18, -3.7253e-21, 2.9931e-25),
    5: (0.0, -1.8281e-06, -1.6585e-10, -1.738e-14, -1.3368e-17, 9.8454e-21, -9.5039e-25),
    6: (0.0, -1.3793e-06, -4.3154e-10, 9.9776e-14, -3.0724e-17, 1.5142e-20, -2.3041e-24),
    14: (0.0, 5.2256e-07, -4.6735e-10, -2.3299e-14, 3.0608e-17, 1.9759e-21, -4.1345e-24),
    15: (0.0, 1.1857e-06, -5.3358e-10, 1.485e-13, -7.6509e-17, 4.1679e-20, -8.7734e-24),
    16: (0.0, -1.5543e-06, 2.4641e-09, -1.4266e-12, 3.3578e-16, 6.7132e-21, -8.1106e-24),
}  # fmt: skip


def rows(d4, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (144.6311, 12.0, 1.62409),  # 1
        (215.9846, 14.48, None),
        (-19606.4994, 8.95, 1.49354),
        (-4146.6201, d4, None),
        (83.9872, 9.5, 1.49354),  # 5
        (81.769, 9.54, None),
        (-278.1134, 5.81, 1.73432),
        (107.8228, 0.04, None),
        (108.1114, 24.02, 1.64129),
        (-175.6724, 0.2, None),  # 10
        (99.2294, 22.43, 1.59142),
        (-262.3674, 5.7, None),
        (0.0, 25.0106, None),
        (200.0083, 9.0, 1.49354),
        (166.2227, d15, None),  # 15
        (-56.8907, 4.0, 1.49354),
        (-65.0, 8.7, 1.439),
        (0.0, 6.5, 1.539),
        (0.0, -0.01164, None),  # 19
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
