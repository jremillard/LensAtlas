"""Zoom lens, 11 elements, 1 to 1.477 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d22
    1: (0.8868, 1.532387),
    2: (0.5009, 1.659951),
    3: (0.04167, 1.88103),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.02932, 0.00101, 6.3508e-05, 0.00042858),
}  # fmt: skip


def rows(d8, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (3.62737, 0.08333, 1.62299),  # 1
        (1.04256, 0.51881, None),
        (1.93277, 0.1274, 1.58267),
        (1.28198, 0.17065, None),
        (2.19293, 0.12794, 1.62299),  # 5
        (0.92838, 0.09632, None),
        (0.96092, 0.17802, 1.72),
        (2.14754, d8, None),
        (2.25698, 0.08093, 1.6393),
        (16.56349, 0.0125, None),  # 10
        (1.30828, 0.11431, 1.60311),
        (4.82481, 0.13649, None),
        (0.0, 0.17346, None),
        (2.49549, 0.1086, 1.62299),
        (-2.24538, 0.075, None),  # 15
        (-0.88319, 0.11667, 1.62004),
        (1.53172, 0.0625, None),
        (-2.54252, 0.04167, 1.80518),
        (2.38707, 0.125, 1.72),
        (-0.94478, 0.00833, None),  # 20
        (-6.06387, 0.10417, 1.7725),
        (-1.61488, d22, None),  # 22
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
