"""Zoom lens, 14 elements, 1 to 67.2 mm, f/2.02 to 6.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d17, d20
    1: (0.63, 14.59, 0.4, 4.74),
    2: (11.46, 3.76, 4.07, 1.07),
    3: (14.17, 1.05, 0.6, 4.54),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-2.14345, -0.000428672, 0.000211439, -3.05526e-05, 2.86864e-06),
    14: (-2.01759, -0.000384325, 0.000110427, -5.95803e-06, 0.0),
    20: (-36.1568, 0.00311685, -0.00127172, 0.000154279, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (21.736, 0.58, 1.84666),  # 1
        (12.105, 2.19, 1.497),
        (-191.586, 0.08, None),
        (12.295, 1.29, 1.804),
        (36.371, d5, None),  # 5
        (12.597, 0.27, 1.883),
        (1.74, 0.8, None),
        (-2.912, 0.27, 1.883),
        (9.701, 0.08, None),
        (5.817, 0.96, 1.92286),  # 10
        (-14.057, d11, None),
        (0.0, 0.24, None),
        (8.096, 1.34, 1.58313),
        (-6.559, 0.09, None),
        (13.132, 1.16, 1.54928),  # 15
        (-3.757, 0.27, 1.84666),
        (-7.235, d17, None),
        (-5.626, 0.77, 1.66443),
        (-3.006, 0.38, 1.58313),
        (9.042, d20, None),  # 20
        (14.947, 0.53, 1.48749),
        (-12.933, 0.08, None),
        (3.898, 0.33, 1.84666),
        (2.3, 0.2, None),
        (3.42, 0.62, 1.6968),  # 25
        (-53.262, 1.1, None),
        (0.0, 1.04, 1.51633),
        (0.0, 1.02, None),  # 28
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
