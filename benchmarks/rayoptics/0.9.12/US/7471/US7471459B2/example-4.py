"""Zoom lens, 6 elements, 6.809 to 19.747 mm, f/3.34 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.34  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (10.75, 5.22, 1.86),
    2: (4.21, 5.97, 3.91),
    3: (0.58, 6.26, 8.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.00011568, -1.45503e-05, 1.52852e-06, -4.11662e-08),
    6: (0.0, -0.000151567, 5.06933e-05, -3.20524e-06, 3.54327e-07),
    9: (0.0, 0.00249728, 0.000238997, -1.91765e-05, 5.71179e-06),
    10: (0.0, -0.00574352, -0.000559898, 0.000135762, -3.60148e-06),
    11: (0.0, -0.00541979, -0.000265317, 7.68566e-05, -1.65036e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-31.828, 0.7, 1.883),  # 1
        (7.165, 0.78, None),
        (9.148, 1.52, 1.84666),
        (33.352, d4, None),
        (0.0, -0.18, None),  # 5
        (4.692, 1.67, 1.6779),
        (-12.027, 0.5, 2.00069),
        (77.997, 2.59, 1.58313),
        (-55.116, d9, None),
        (-30.436, 0.8, 1.50913),  # 10
        (23.726, d11, None),
        (0.0, 0.84, 1.53996),
        (0.0, 0.26, None),
        (0.0, 0.49, 1.51633),
        (0.0, 0.59, None),  # 15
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
