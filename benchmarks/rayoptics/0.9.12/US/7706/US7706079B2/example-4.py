"""Zoom projection lens, 11 elements, 16.12 to 19.34 mm, f/1.58 to 1.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d5, d9, d12, d19, d23
    1: (9.49, 9.66, 17.78, 0.74, -0.1890562),
    2: (8.01, 0.79, 21.88, 6.98, -0.272664),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (0.0, 9.5770555e-05, -3.298726e-05, 1.7562559e-06, -8.1070592e-08, -3.0735421e-09, 1.0370446e-10, 1.0254142e-11, 9.9327585e-14, -3.776747e-14, -3.0126874e-15, -5.1805087e-17, 1.118366e-17, 1.0556827e-18, -6.299587e-20),
    13: (0.0, -5.359958e-06, 0.00020243816, -4.2174867e-06, -8.9207677e-07, -5.4129309e-08, 1.3515933e-10, 1.959032e-10, 3.9350556e-11, 3.5025992e-12, 3.5647273e-14, -3.5937288e-14, -6.3457578e-15, -3.9792834e-16, 9.2239928e-17),
    14: (0.0, 0.0, 0.00021986913, 0.0, -1.2950452e-06, -2.8902678e-08, 1.8075289e-09, 2.6340159e-10, 1.4587862e-11, 8.0499326e-14, -1.2339364e-13, -1.2906191e-14, -6.0736038e-16, 4.2881279e-17, 1.3436385e-17),
}  # fmt: skip


def rows(d5, d9, d12, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (62.61, 1.8, 1.7725),  # 1
        (21.94, 0.14, 1.52771),
        (18.831, 11.13, None),
        (-105.158, 1.6, 1.48749),
        (37.545, d5, None),  # 5
        (-314.775, 2.66, 1.7552),
        (-88.177, 0.2, None),
        (39.919, 3.67, 1.801),
        (107.901, d9, None),
        (49.814, 5.43, 1.7725),  # 10
        (-57.283, 1.3, 1.84666),
        (-161.866, d12, None),
        (-35.023, 1.5, 1.80348),
        (-93.034, 4.02, None),
        (-20.491, 1.2, 1.84666),  # 15
        (266.46, 4.79, 1.60311),
        (-27.372, 0.2, None),
        (-184.022, 7.24, 1.6516),
        (-21.771, d19, None),
        (60.055, 5.89, 1.6968),  # 20
        (-82.035, 7.4, None),
        (0.0, 29.5, 1.5168),
        (0.0, d23, None),  # 23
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
