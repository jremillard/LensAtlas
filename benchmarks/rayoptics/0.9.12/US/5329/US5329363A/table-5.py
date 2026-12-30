"""Projection lens for a television tube, 66.31 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12
    1: (588.5231, 23.622),
    2: (656.4414, 23.104),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.0109e-06, -8.2597e-10, 1.217e-13, 7.555e-17, 8.7298e-21, -5.9445e-24),
    2: (0.0, -2.9455e-07, 6.9903e-10, -3.0506e-13, 1.0098e-15, -7.8244e-19, 2.1627e-22),
    3: (0.0, 1.4267e-06, 2.1508e-10, -7.5383e-14, -5.8333e-17, -3.8431e-21, 9.0962e-24),
    4: (0.0, 1.0641e-06, -4.2445e-10, 2.6191e-13, -3.2967e-19, -2.5491e-20, 2.1725e-23),
    8: (0.0, 2.4624e-06, 1.4061e-09, -8.5342e-13, 2.0272e-16, 4.4745e-19, -1.7132e-22),
    9: (0.0, 2.1202e-06, 2.3803e-10, 3.2076e-13, -5.5872e-16, -5.6202e-19, 5.4357e-22),
    11: (0.0, -1.29e-06, -3.3311e-09, 1.0466e-11, -1.5627e-14, 1.1768e-17, -3.1093e-21),
    12: (0.0, -3.0486e-07, 1.8599e-09, -4.275e-12, 9.7213e-15, -8.4482e-18, 3.7316e-21),
    13: (0.0, -7.9712e-06, 2.0006e-08, -4.0203e-11, 3.7811e-14, -1.3403e-17, -1.2379e-21),
}  # fmt: skip


def rows(d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (78.19, 8.0, 1.49354),  # 1
        (116.7615, 9.89379, None),
        (-163.1777, 6.0, 1.49354),
        (-136.3949, -1.0, None),
        (0.0, 2.0, None),  # 5
        (69.0, 23.0, 1.64129),
        (-119.5329, 1.0, None),
        (-275.9568, 6.0, 1.49354),
        (-534.2955, 2.23492, None),
        (0.0, 4.47761, None),  # 10
        (-201.2641, 7.0, 1.49354),
        (-78.7904, d12, None),
        (-38.1463, 4.0, 1.49354),
        (-38.5, 9.0, 1.433),
        (0.0, 13.1, 1.566),  # 15
        (-350.0, 0.00117, None),  # 16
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
