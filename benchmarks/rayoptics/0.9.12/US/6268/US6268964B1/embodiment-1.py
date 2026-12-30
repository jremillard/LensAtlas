"""Zoom lens, 8 elements, 5.28 to 13.5 mm, f/2.8 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.26  # no value depends on it

POSITIONS = {  # d8, d9, d17, d19
    1: (13.016, 8.99, 5.752, 0.0009498437),
    2: (8.282, 7.698, 7.044, 0.001234771),
    3: (5.607, 6.406, 8.336, 0.001481166),
    4: (4.09, 5.114, 9.628, 0.001519884),
    5: (3.288, 3.822, 10.92, 0.001729265),
    6: (2.959, 2.53, 12.212, 0.001954806),
    7: (2.959, 1.238, 13.504, 0.002195791),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -0.0007345, -1.27e-05, -2.706e-07),
}  # fmt: skip


def rows(d8, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (23.001, 1.3, 1.83481),  # 1
        (9.519, 3.064, None),
        (-78.783, 2.111, 1.80518),
        (-18.069, 0.5, None),
        (-50.606, 1.1, 1.834),  # 5
        (8.208, 1.724, None),
        (10.277, 2.2, 1.80518),
        (28.368, d8, None),
        (0.0, d9, None),
        (8.837, 2.391, 1.6516),  # 10
        (66.089, 0.123, None),
        (10.132, 2.892, 1.58913),
        (-26.075, 0.438, None),
        (-16.474, 1.2, 1.80518),
        (12.656, 1.875, None),  # 15
        (23.608, 1.827, 1.6691),
        (-53.449, d17, None),
        (0.0, 5.0, 1.51633),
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = focal_length(lens)
print(json.dumps(out))
