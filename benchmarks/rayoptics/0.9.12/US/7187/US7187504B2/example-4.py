"""Zoom lens, 13 elements, 1 to 19.75 mm, f/1.65 to 3.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d18, d21, d26
    1: (0.14, 7.43, 0.45, 1.9, 0.398908),
    2: (5.13, 0.23, 1.81, 2.74, 0.391839),
    3: (6.08, 0.19, 0.22, 3.43, 0.396507),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.00223929, -0.000676013, 0.000350842, 0.000115932, 0.00015321, 0.000156987),
    14: (2.72962, -0.0113848, -0.00100212, 0.000260387, 0.000157109, -9.63308e-05),
    24: (-2.19862, -0.0146808, 0.0584113, -0.0138768, -0.0747825, 0.048141),
}  # fmt: skip


def rows(d6, d12, d18, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (8.769, 0.29, 1.84666),  # 1
        (6.493, 0.12, None),
        (6.993, 1.02, 1.43387),
        (-32.095, 0.05, None),
        (5.526, 0.85, 1.496999),  # 5
        (18.437, d6, None),
        (10.618, 0.15, 1.772499),
        (1.998, 0.68, None),
        (-2.941, 0.15, 1.603112),
        (2.815, 0.21, None),  # 10
        (3.281, 0.44, 1.92286),
        (8.599, d12, None),
        (0.0, 0.32, None),
        (4.865, 0.7, 1.696797),
        (-8.557, 0.05, None),  # 15
        (12.257, 0.17, 1.846659),
        (2.317, 1.07, 1.696797),
        (-3.875, d18, None),
        (-4.74, 0.15, 1.603112),
        (1.451, 0.49, 1.84666),  # 20
        (2.504, d21, None),
        (2.389, 0.15, 1.84666),
        (1.2, 1.16, 1.583126),
        (-2.468, 0.24, None),
        (0.0, 0.9, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
