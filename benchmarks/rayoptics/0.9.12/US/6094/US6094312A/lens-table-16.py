"""Zoom lens, 10 elements, 1 to 6 mm, f/1.85 to 2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d16, d21
    1: (0.2, 2.35, 0.31, 1.14, 0.594671),
    2: (1.79, 0.76, 0.81, 0.64, 0.590207),
    3: (2.24, 0.3, 0.63, 0.82, 0.592697),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.654, -0.05235, -0.01093, 0.01205, -0.01465),
    19: (-0.5996, 0.02686, -0.006032, -0.01379, -0.00186),
}  # fmt: skip


def rows(d5, d11, d14, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (6.215, 0.28, 1.846659),  # 1
        (3.9, 1.42, 1.603112),
        (-111.124, 0.04, None),
        (2.879, 0.84, 1.603112),
        (6.193, d5, None),  # 5
        (5.998, 0.12, 1.806098),
        (0.991, 0.46, None),
        (-2.633, 0.12, 1.806098),
        (2.041, 0.21, None),
        (2.343, 0.44, 1.846659),  # 10
        (42.205, d11, None),
        (0.0, 0.27, None),
        (2.27, 0.73, 1.583126),
        (-1.862, d14, None),
        (-6.532, 0.2, 1.806098),  # 15
        (2.829, d16, None),
        (1.873, 0.15, 1.846659),
        (1.085, 0.85, 1.583126),
        (-2.044, 0.49, None),
        (0.0, 1.05, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
