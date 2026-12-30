"""Zoom lens, 10 elements, 4.841 to 45.005 mm, f/1.46 to 2.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d19
    1: (0.7, 14.01, 6.063, 1.015, 1.489464),
    2: (10.44, 4.27, 1.423, 5.655, 1.487687),
    3: (13.218, 1.492, 4.824, 2.254, 1.47847),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (1.19086, 0.00067636, 3.84156e-05, -3.5863e-07),
    11: (-0.652397, -9.97655e-05, -3.13284e-07, 0.0),
    12: (-7.30379, -2.08333e-05, -3.28248e-08, 0.0),
    16: (0.306179, -0.000243589, -9.73397e-06, 1.33719e-07),
}  # fmt: skip


def rows(d5, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (50.914, 0.9, 1.80518),  # 1
        (18.815, 4.38, 1.60311),
        (-62.375, 0.2, None),
        (14.3, 2.5, 1.6968),
        (33.778, d5, None),  # 5
        (33.778, 0.6, 1.7725),
        (4.871, 2.38, None),
        (-6.1, 0.8, 1.66547),
        (7.007, 1.68, 1.80518),
        (-53.117, d10, None),  # 10
        (9.271, 4.26, 1.66547),
        (-17.003, 0.1, None),
        (7.638, 2.81, 1.51633),
        (171.455, 0.6, 1.84666),
        (5.623, d15, None),  # 15
        (7.94, 2.65, 1.5145),
        (-35.233, d17, None),
        (0.0, 4.3, 1.51633),
        (0.0, d19, None),  # 19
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
out["fw_f1"] = None  # this program cannot calculate it
out["fw_f2"] = None  # this program cannot calculate it
out["fw_f3"] = None  # this program cannot calculate it
out["fw_f4"] = None  # this program cannot calculate it
print(json.dumps(out))
