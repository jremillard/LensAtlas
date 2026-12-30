"""Projection television lens with better contrast, 101-102 mm, F/1.23-1.25, table 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12, d16
    1: (1209.6, 45.53, 0.009),
    2: (1021.6, 46.724, -0.001),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.5195e-07, -1.0713e-10, 3.1479e-14, -5.7484e-18, 6.1604e-22, -8.9173e-26),
    2: (-193.98, 1.1325e-07, -7.2072e-11, -8.3839e-15, -1.2759e-20, -8.5801e-22, 1.6785e-25),
    4: (0.0, -2.8412e-07, -3.4636e-11, -1.0778e-13, 3.5508e-17, -8.3433e-21, 1.5423e-24),
    5: (0.0, -1.4043e-06, 1.89e-10, 2.8916e-15, -3.9504e-17, 1.8623e-20, -1.9552e-24),
    8: (0.0, -1.3276e-06, 2.2532e-10, -3.7469e-13, 6.8848e-17, 6.1456e-20, -2.0995e-23),
    9: (0.0, -1.1185e-06, -5.9118e-10, -3.0478e-14, 7.588e-17, 1.5753e-20, -1.0854e-23),
    11: (0.0, 9.1156e-07, 1.7192e-10, 7.061e-13, -5.3712e-16, 1.8891e-19, -3.5346e-23),
    12: (0.0, 1.153e-06, 1.5285e-09, -8.8458e-13, 9.0388e-16, -4.261e-19, 5.8397e-23),
    13: (0.0, -1.7092e-06, 2.6669e-09, -3.0629e-12, 2.0327e-15, -6.9802e-19, 9.9679e-23),
}  # fmt: skip


def rows(d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (252.8463, 12.0, 1.49354),  # 1
        (-409.4738, 9.99443, None),
        (0.0, 5.89278, None),
        (626.2584, 8.8, 1.59495),
        (90.3502, 2.1, None),  # 5
        (136.2313, 23.0, 1.59142),
        (-136.2313, 1.0, None),
        (73.4121, 13.0, 1.49354),
        (122.0014, 6.65119, None),
        (0.0, 5.9, None),  # 10
        (1027.6169, 10.5, 1.49354),
        (-159.0282, d12, None),
        (-53.0869, 5.3, 1.49354),
        (-56.0, 12.0, 1.43),
        (0.0, 14.8, 1.565),  # 15
        (-600.0, d16, None),  # 16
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
print(json.dumps(out))
