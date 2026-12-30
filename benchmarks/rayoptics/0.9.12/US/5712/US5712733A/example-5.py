"""Zoom lens, 10 elements, 1 to 16 mm, f/1.65 to 2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d15, d21
    1: (0.22, 5.78, 2.46, 1.476668),
    2: (4.04, 1.96, 1.35, 2.585263),
    3: (5.12, 0.88, 2.68, 1.255535),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.8542, -0.004817, -0.0003602, 9.95e-07, 6.594e-06),
    19: (13.35, 0.01032, -0.001214, 2.264e-05, 0.000333),
}  # fmt: skip


def rows(d5, d11, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (10.951, 0.31, 1.84666),  # 1
        (5.725, 1.2, 1.603412),
        (-107.51, 0.05, None),
        (5.361, 0.73, 1.712995),
        (15.593, d5, None),  # 5
        (14.951, 0.14, 1.772499),
        (1.359, 0.61, None),
        (-2.942, 0.14, 1.696797),
        (2.942, 0.18, None),
        (2.971, 0.36, 1.84666),  # 10
        (33.715, d11, None),
        (0.0, 0.26, None),
        (4.129, 1.07, 1.583126),
        (-3.446, 0.17, 1.834),
        (-6.892, d15, None),  # 15
        (3.068, 0.17, 1.84666),
        (1.775, 0.02, None),
        (1.816, 0.99, 1.583126),
        (-6.754, 0.71, None),
        (0.0, 1.03, 1.51633),  # 20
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
