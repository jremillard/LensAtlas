"""Zoom projection lens for a pixel panel, 320.597 to 388.269 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d13, d16
    1: (3229.58, 5.227, -69.256, 9.957),
    2: (8319.72, 5.227, -92.613, 9.99),
    3: (2322.07, 5.227, -52.312, 9.935),
    4: (8331.49, 14.7, -116.47, 9.997),
    5: (8312.39, 0.777, -80.14, 9.993),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, -7.045e-07, -1.4118e-11, -4.6437e-14, 2.0991e-17, -8.3654e-21, 1.8668e-24),
    7: (0.0, -5.8899e-07, 1.3633e-12, 5.5836e-14, -8.2367e-17, 3.4781e-20, -4.8293e-24),
    10: (0.0, -4.2671e-08, 2.3388e-10, -1.2627e-13, 6.6272e-17, -2.364e-20, 3.6813e-24),
    12: (0.0, -5.3253e-07, -1.0642e-10, 3.9159e-14, -9.0601e-18, 6.1443e-21, -1.7273e-24),
    13: (0.0, -4.8337e-07, 1.0322e-10, -3.0287e-14, 1.756e-17, -4.5633e-21, 3.8509e-25),
    16: (-1.0, -2.9975e-09, 1.163e-14, -2.8304e-20, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d13, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (0.0, 5.0, None),  # 1
        (83.1719, 13.0, 1.65844),
        (233.9264, 13.33, None),
        (-485.5457, 6.47, 1.64769),
        (105.3363, 25.75, None),  # 5
        (154.1888, 10.0, 1.49176),
        (174.3731, 2.0, None),
        (284.2298, 14.7, 1.58913),
        (-139.0179, d9, None),
        (-585.4332, 11.69, 1.49176),  # 10
        (-164.0203, 15.47, None),
        (-131.3993, 7.79, 1.49176),
        (452.6431, d13, None),
        (0.0, 321.37, None),
        (0.0, 2.0, 1.49176),  # 15
        (-145.176, d16, None),  # 16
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
