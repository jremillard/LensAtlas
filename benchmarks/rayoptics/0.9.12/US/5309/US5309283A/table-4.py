"""Projection lens for a television tube, 115.1 mm, F/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d15
    1: (1263.076, 1.233, 71.992),
    2: (1466.42, 1.04, 70.624),
    3: (1603.339, 1.0, 69.89),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, 2.122e-07, -4.3823e-11, 2.2121e-14, -2.0615e-18, 4.2281e-22, -4.0955e-25),
    5: (0.0, -6.181e-07, 6.9851e-11, -2.8868e-14, 1.8352e-19, 1.8032e-21, -1.808e-24),
    6: (0.0, -2.197e-06, -3.6701e-10, 2.0169e-14, 2.6033e-17, 2.7029e-20, -7.9247e-24),
    7: (0.0, -1.2539e-06, -4.9393e-10, 2.3141e-13, -2.6285e-17, 1.2458e-20, -1.8207e-24),
    14: (0.0, 1.0202e-06, -5.9695e-11, 3.8512e-14, -2.0203e-17, 2.4522e-21, -1.6502e-25),
    15: (0.0, 1.5664e-06, 1.2304e-10, -6.8053e-14, 6.2021e-17, -1.5021e-20, 1.4658e-24),
    16: (0.0, -6.7977e-07, 8.2191e-10, -4.8179e-13, 2.9742e-16, -1.0788e-19, 1.8002e-23),
}  # fmt: skip


def rows(d7, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.0, None),  # 1
        (120.835, 13.68, 1.65222),
        (326.1831, 9.97889, None),
        (-179.0119, 8.95, 1.49354),
        (-1531.4489, 5.98212, None),  # 5
        (403.3625, 10.89, 1.49354),
        (-536.1054, d7, None),
        (-170.4515, 5.81, 1.79192),
        (161.1661, 0.0581, None),
        (162.1419, 27.19775, 1.64129),  # 10
        (-156.1028, 0.29051, None),
        (91.6812, 27.58, 1.59142),
        (-276.598, 7.26911, None),
        (-576.2726, 10.89, 1.49354),
        (1976.2529, d15, None),  # 15
        (-55.5302, 4.0, 1.49354),
        (-64.0, 8.7, 1.439),
        (0.0, 6.5, 1.539),
        (0.0, 0.00501, None),  # 19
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
