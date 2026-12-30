"""Zoom lens, 8 elements, 22.5 to 107.28 mm, f/5.9 to 10.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d14, d16
    1: (0.975, 1.2, 8.076, 5.407812),
    2: (9.492, 7.702, 1.575, 34.620635),
    3: (10.744, 8.476, 0.8, 43.188304),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, 1.9747007e-05, 7.7154885e-07, -7.1781195e-08, 2.8879144e-09, -3.7463299e-11),
    11: (0.0, -3.359638e-05, 3.5145739e-07, -5.6353071e-08, 5.1675273e-09, -1.9104404e-11),
    12: (0.0, 0.00050181255, 2.1558155e-09, -2.4517692e-05, 1.6685729e-06, -4.5918002e-08),
    15: (-0.4601, 7.341028e-05, 4.0176103e-07, -2.2097144e-09, 1.0862653e-09, -8.6080466e-12),
    16: (0.0, -8.728311e-05, 6.9193831e-08, 6.9984864e-09, -2.5989654e-11, 0.0),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (25.821, 3.512, 1.48749),  # 1
        (-29.186, 0.8, 1.84666),
        (-108.165, d3, None),
        (-34.769, 0.8, 1.85),
        (11.452, 0.205, None),  # 5
        (12.452, 2.6, 1.7985),
        (62.752, 0.8, None),
        (11.949, 2.595, 1.48749),
        (-22.818, d9, None),
        (0.0, 3.319, None),  # 10
        (-5.595, 0.9, 1.5834),
        (-6.988, 0.567, None),
        (-31.784, 3.774, 1.58913),
        (-7.3, d14, None),
        (-8.013, 1.6, 1.7545),  # 15
        (0.0, d16, None),  # 16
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
