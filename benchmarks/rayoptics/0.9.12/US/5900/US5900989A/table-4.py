"""Zoom projection lens for a pixel panel, 142.786 to 155.789 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d6, d9, d17, d18
    1: (4205.14, 11.24, 17.4, 53.58, -269.58, 503.994),
    2: (4202.03, 11.24, 10.27, 60.756, -265.987, 503.994),
    3: (4197.42, 11.24, 3.0, 67.976, -261.753, 503.994),
    4: (1597.88, 7.775, 10.27, 60.756, -257.944, 503.994),
    5: (10596.5, 12.771, 10.27, 60.756, -269.299, 503.994),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.055e-07, 2.9273e-11, -6.7828e-16, -4.5421e-19, 5.1109e-23, -1.8247e-27),
    2: (-0.6, -2.4894e-07, 1.5645e-11, -1.2814e-14, 9.9261e-18, -2.5832e-21, 1.9012e-25),
}  # fmt: skip


def rows(d4, d6, d9, d17, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (117.8894, 12.0, 1.49176),  # 1
        (49.7129, 196.6664, None),
        (243.87, 9.0, 1.80518),
        (0.0, d4, None),
        (-1257.837, 7.0, 1.834),  # 5
        (276.8531, d6, None),
        (224.4526, 15.0, 1.48749),
        (-95.9987, 7.0, 1.59551),
        (-156.4273, d9, None),
        (223.8968, 11.0, 1.48749),  # 10
        (0.0, 0.3, None),
        (268.1102, 9.0, 1.80518),
        (147.0862, 7.3, None),
        (503.3765, 16.5, 1.48749),
        (-175.6372, 7.36, None),  # 15
        (-105.1167, 9.0, 1.80518),
        (-149.8025, d17, None),
        (0.0, d18, None),  # 18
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
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table)
out["f_5"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
print(json.dumps(out))
