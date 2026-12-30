"""Four-element projection lens for a liquid crystal panel that keeps its focus when warm, 285 mm, F/5.32-5.75, table 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d10
    1: (1672.75, 28.953, 340.002),
    2: (2364.38, 12.154, 339.981),
    3: (3604.58, -1.15, 339.999),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.6393e-07, -1.1784e-11, -1.3099e-14, 2.2801e-18, 4.4042e-22, -9.4946e-26),
    2: (0.0, -7.8185e-08, -5.958e-11, 5.902e-15, -7.3477e-17, 2.5485e-20, -5.4606e-24),
    3: (-1.0, 6.0354e-07, 1.3211e-10, -2.7169e-15, 8.6146e-18, -4.2816e-22, 1.538e-24),
    4: (0.0, 1.7471e-07, 1.496e-10, -2.8015e-14, 1.6531e-17, 5.4072e-21, -2.6405e-24),
    6: (0.0, 2.7107e-07, -6.2968e-10, 1.1631e-13, -1.3853e-16, 3.0894e-19, -1.775e-22),
    7: (0.0, 6.5144e-07, -3.7034e-10, -4.3124e-13, 9.3495e-16, -5.5753e-19, 1.0636e-22),
}  # fmt: skip


def rows(d9, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (258.916, 6.07, 1.49354),  # 1
        (56.6977, 33.17298, None),
        (76.3417, 30.0, 1.49354),
        (-148.4735, 12.0, None),
        (0.0, 17.6317, None),  # 5
        (-77.4, 4.38, 1.59495),
        (1611.626, 5.21125, None),
        (-162.8412, 10.0, 1.64129),
        (-64.7685, d9, None),
        (0.0, d10, None),  # 10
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
