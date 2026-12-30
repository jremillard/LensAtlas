"""Zoom projection lens for a pixel panel, 142.22 to 155.824 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d6, d9, d17, d18
    1: (4205.2, 11.518, 20.76, 48.23, -249.99, 504.035),
    2: (4200.19, 11.518, 11.522, 57.514, -245.654, 504.035),
    3: (4195.98, 11.518, 3.0, 65.983, -241.09, 504.035),
    4: (1594.6, 7.775, 11.522, 57.514, -237.388, 504.035),
    5: (10598.6, 13.252, 11.522, 57.514, -249.113, 504.035),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.228e-07, 3.3804e-11, -6.7708e-16, -4.3472e-19, 4.8435e-23, -1.5927e-27),
    2: (-0.6, -3.1725e-07, 5.6735e-12, -1.3489e-14, 1.0145e-17, -2.6514e-21, 2.0405e-25),
}  # fmt: skip


def rows(d4, d6, d9, d17, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (139.1783, 12.0, 1.49176),  # 1
        (51.288, 224.88409, None),
        (246.8481, 9.0, 1.80518),
        (0.0, d4, None),
        (0.0, 7.0, 1.834),  # 5
        (252.9223, d6, None),
        (273.0633, 17.0, 1.48749),
        (-114.4438, 7.0, 1.62004),
        (-179.9972, d9, None),
        (103.74, 22.0, 1.48749),  # 10
        (-483.1217, 0.3, None),
        (0.0, 9.0, 1.7859),
        (102.3704, 8.6, None),
        (199.2325, 26.5, 1.497),
        (-95.2652, 1.2, None),  # 15
        (-90.2695, 8.5, 1.7859),
        (-207.3439, d17, None),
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
