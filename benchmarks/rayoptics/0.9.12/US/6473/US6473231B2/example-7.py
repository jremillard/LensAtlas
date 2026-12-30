"""Zoom lens, 15 elements, 1 to 11.82 mm, f/1.66 to 2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d23, d33
    1: (0.18, 4.87, 1.57, 1.054726),
    2: (3.71, 1.34, 0.83, 1.809232),
    3: (4.71, 0.34, 1.57, 1.064373),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.837349, -0.00462595, -0.000958087, 3.38343e-05),
    23: (15.6127, 0.00287554, 0.000134138, 5.55133e-05),
    24: (0.25342, -0.00212625, 0.000163471, -1.34379e-05),
}  # fmt: skip


def rows(d5, d13, d23, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (9.925, 0.29, 1.84666),  # 1
        (5.595, 1.12, 1.48749),
        (-43.779, 0.04, None),
        (5.26, 0.75, 1.696797),
        (19.736, d5, None),  # 5
        (8.248, 0.18, 1.882997),
        (1.49, 0.64, None),
        (-3.502, 0.14, 1.834807),
        (-108.997, 0.1, None),
        (2.62, 0.58, 1.84666),  # 10
        (-4.432, 0.05, None),
        (-3.132, 0.14, 1.804),
        (4.496, d13, None),
        (0.0, 0.96, None),
        (-3.797, 0.27, 1.6779),  # 15
        (5.698, 0.48, 1.761821),
        (-8.672, 0.16, None),
        (9.112, 0.17, 1.84666),
        (4.683, 0.02, None),
        (5.105, 0.43, 1.48749),  # 20
        (-1309.349, 0.16, None),
        (8.305, 0.5, 1.58913),
        (-9.804, d23, None),
        (5.88, 0.59, 1.583126),
        (-10.117, 0.05, None),  # 25
        (5.327, 0.18, 1.84666),
        (2.419, 0.89, 1.48749),
        (-9.512, 0.46, None),
        (0.0, 0.32, 1.51633),
        (0.0, 0.32, 1.55232),  # 30
        (0.0, 0.17, 1.55671),
        (0.0, 3.19, 1.58913),
        (0.0, d33, None),  # 33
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
