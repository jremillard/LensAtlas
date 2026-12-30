"""Wide projection television lens, 66.7-67 mm, F/1.12, table 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d14
    1: (658.093, 27.083, 0.0),
    2: (743.646, 26.579, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.0702e-06, -6.0534e-10, 4.7302e-14, 8.7022e-17, 1.7536e-20, 2.4543e-23),
    2: (0.0, -9.0896e-07, 2.8371e-09, -4.0459e-13, 3.1778e-16, -1.1017e-18, 4.2539e-22),
    3: (0.0, 2.5026e-06, 7.8734e-10, -4.3261e-13, -6.674e-16, -5.1589e-19, 3.0118e-22),
    4: (0.0, 8.6374e-07, -2.2925e-09, 2.6467e-13, -1.2023e-16, 6.2579e-21, 8.8362e-23),
    7: (0.0, -4.156e-06, 3.706e-09, -4.2118e-12, -1.5824e-16, 6.5362e-19, 5.4656e-22),
    8: (0.0, -3.6525e-06, -7.564e-11, -6.6934e-13, -1.3326e-15, 4.3664e-19, 7.9491e-22),
    9: (0.0, -7.3001e-07, 6.0194e-10, 5.2717e-12, -8.7998e-15, 7.9791e-18, -2.6947e-21),
    10: (0.0, 6.1664e-07, 4.2629e-09, -8.9931e-12, 1.7183e-14, -1.1904e-17, 2.7699e-21),
    11: (0.0, -8.1718e-06, 1.8833e-08, -3.7507e-11, 4.1526e-14, -2.3411e-17, 4.8657e-21),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (72.7223, 8.0, 1.59495),  # 1
        (361.1625, 4.29159, None),
        (-248.8336, 6.0, 1.59495),
        (96.6956, 0.5, None),
        (96.3719, 18.93274, 1.64129),  # 5
        (-96.3719, 0.5, None),
        (59.6381, 7.0, 1.49354),
        (73.746, 7.29646, None),
        (630.1397, 10.0, 1.49354),
        (-78.2915, d10, None),  # 10
        (-40.9837, 4.0, 1.49354),
        (-41.3, 9.0, 1.433),
        (0.0, 13.1, 1.566),
        (-350.0, d14, None),  # 14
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
