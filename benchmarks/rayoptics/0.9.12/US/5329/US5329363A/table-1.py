"""Projection lens for a television tube, 66.44 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12
    1: (589.9412, 23.922),
    2: (657.5096, 23.433),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.2136e-06, -9.9619e-10, 8.9552e-14, 8.7857e-17, 1.5777e-20, -6.3718e-24),
    2: (0.0, -1.0042e-06, 5.4612e-10, -1.0657e-13, 1.0915e-15, -7.8015e-19, 1.7184e-22),
    3: (0.0, 1.3087e-06, 4.9028e-10, -7.0885e-14, -3.4999e-17, -1.18e-21, -1.532e-24),
    4: (0.0, 4.0901e-07, -7.5018e-10, 1.2274e-13, 2.1116e-17, 9.4434e-21, -7.3495e-24),
    8: (0.0, 2.1083e-06, 1.0001e-09, -1.248e-12, 3.7184e-16, 6.9433e-19, -4.9202e-22),
    9: (0.0, 2.5385e-06, -5.6709e-10, 2.2261e-13, -6.2248e-16, -7.4441e-19, 4.7062e-22),
    11: (0.0, -6.3376e-07, -3.2991e-09, 1.0634e-11, -1.6772e-14, 1.0752e-17, -2.0426e-21),
    12: (0.0, -4.592e-09, 2.1818e-09, -5.1313e-12, 9.486e-15, -8.6088e-18, 3.6857e-21),
    13: (0.0, -9.5364e-06, 2.2496e-08, -4.3195e-11, 3.816e-14, -1.2814e-17, -1.0806e-21),
}  # fmt: skip


def rows(d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (77.1396, 8.0, 1.59495),  # 1
        (151.1157, 8.74102, None),
        (-131.2703, 10.0, 1.49354),
        (-111.2819, -3.3, None),
        (0.0, 3.8, None),  # 5
        (69.0, 20.0, 1.64129),
        (-166.1969, 0.5, None),
        (-153.333, 6.0, 1.49354),
        (-289.5144, 2.19659, None),
        (0.0, 4.0, None),  # 10
        (-270.5104, 7.0, 1.49354),
        (-86.4218, d12, None),
        (-40.6238, 4.0, 1.49534),
        (-38.7, 9.0, 1.433),
        (0.0, 13.1, 1.566),  # 15
        (-350.0, -0.00183, None),  # 16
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
