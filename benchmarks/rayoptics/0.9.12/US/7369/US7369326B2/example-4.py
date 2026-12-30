"""Zoom lens, 10 elements, 7.88 to 22.47 mm, f/3.32 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d11, d18
    1: (0.6, 9.07, 1.69),
    2: (2.84, 4.48, 6.28),
    3: (7.48, 1.28, 9.48),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 1.31495e-06, -9.76422e-08, 3.18969e-09, -4.72902e-11),
    16: (0.0, 0.00102291, 2.62586e-05, 5.76069e-07, 5.03795e-08),
    21: (0.0, 0.000263373, -4.32951e-06, 2.37044e-07, 0.0),
    22: (0.0, 0.000589313, -1.18035e-05, 1.91559e-07, 3.32403e-09),
}  # fmt: skip


def rows(d4, d11, d18):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (75.163, 0.73, 1.747459),  # 1
        (11.083, 1.72, None),
        (13.632, 2.8, 1.873695),
        (-42.387, d4, None),
        (-36.943, 0.6, 1.883),  # 5
        (10.324, 1.24, None),
        (0.0, 6.42, None),
        (0.0, 0.5, None),
        (0.0, 0.6, 1.679508),
        (9.339, 1.11, 1.851996),  # 10
        (42.613, d11, None),
        (0.0, 0.1, None),
        (7.028, 7.15, 1.808463),
        (-8.932, 0.14, None),
        (-7.9, 0.6, 1.983763),  # 15
        (110.279, 3.5, None),
        (16.558, 1.65, 1.84666),
        (8.125, d18, None),
        (29.672, 0.7, 1.869792),
        (18.182, 0.97, None),  # 20
        (16.066, 3.11, 1.53048),
        (-12.704, 1.44, None),
        (0.0, 0.8, 1.54426),
        (0.0, 0.1, None),
        (0.0, 0.8, 1.5168),  # 25
        (0.0, 0.6, None),  # 26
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
