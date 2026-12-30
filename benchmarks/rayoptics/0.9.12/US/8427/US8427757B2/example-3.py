"""Zoom lens, 13 elements, 5.11 to 48.86 mm, f/3.87 to 6.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.26  # no value depends on it

POSITIONS = {  # d8, d13, d16, d19
    1: (1.0, 15.04, 6.65, 4.0),
    2: (9.49, 6.55, 3.17, 7.48),
    3: (15.58, 0.46, 2.62, 8.13),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 4.82463e-06, 6.24121e-08, 1.52374e-09, 4.43258e-11),
    6: (0.0, -3.40987e-06, -3.46333e-08, 7.48512e-10, 6.07917e-11),
    7: (0.0, -2.26288e-05, -1.85396e-07, -6.29694e-12, 0.0),
    9: (-0.584, 0.000963695, -1.35363e-05, 5.51676e-07, 0.0),
    10: (0.0, 0.000100835, -7.08715e-06, 1.3614e-06, 0.0),
    14: (1.951, -0.00042267, -9.35277e-06, 2.78772e-07, 0.0),
    15: (25.729, -4.50452e-06, -6.1108e-06, 5.09284e-07, 0.0),
    17: (0.433, -0.000275465, 4.07411e-06, 3.2423e-07, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d19):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (123.704, 0.3, 2.00069),  # 1
        (15.106, 2.4, None),
        (0.0, 12.0, 1.90366),
        (0.0, 0.21, None),
        (-452.617, 1.55, 1.7432),  # 5
        (-22.245, 0.2, None),
        (14.601, 2.87, 1.497),
        (-44.75, d8, None),
        (-7.957, 0.3, 1.902),
        (9.394, 0.5, None),  # 10
        (13.84, 2.16, 1.94595),
        (-7.607, 0.3, 1.883),
        (14.935, d13, None),
        (10.223, 1.59, 1.61881),
        (-54.29, 0.2, None),  # 15
        (0.0, d16, None),
        (13.203, 3.35, 1.497),
        (-5.267, 0.3, 1.85026),
        (-8.568, d19, None),
        (-146.414, 0.3, 2.00069),  # 20
        (3.956, 2.56, 1.51633),
        (16.344, 5.2, None),
        (18.61, 0.3, 1.788),
        (9.192, 3.15, 2.00069),
        (-19.913, 0.2, None),  # 25
        (0.0, 0.5, 1.5488),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.37, None),  # 29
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
