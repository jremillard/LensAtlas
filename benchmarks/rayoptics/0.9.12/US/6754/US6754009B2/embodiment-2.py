"""Zoom lens, 11 elements, 2.58 to 24.85 mm, f/1.85 to 2.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.13  # no value depends on it

POSITIONS = {  # d5, d10, d15, d18, d20
    1: (0.48, 10.59, 3.48, 2.0, 0.429568),
    2: (6.17, 4.9, 1.86, 3.62, 0.430983),
    3: (9.59, 1.48, 2.78, 2.7, 0.4326098),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-4.93661, -0.00526492, 9.96493e-05, 3.82e-05, -1.02467e-05, 3.52663e-07),
    12: (-2.61918, 0.00488872, -0.000153963, 1.2613e-05, 1.15105e-06, -1.09076e-08),
    13: (906.059, 0.00169227, 1.92867e-05, 2.23869e-05, -2.39673e-07, 2.54864e-07),
    16: (-13.3896, 0.00763907, -0.000282305, -0.000280274, 7.62791e-05, -6.14683e-06),
}  # fmt: skip


def rows(d5, d10, d15, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (31.508, 0.95, 1.84666),  # 1
        (14.082, 4.96, 1.696797),
        (-130.554, 0.15, None),
        (11.869, 2.35, 1.696797),
        (30.458, d5, None),  # 5
        (29.599, 0.5, 1.882997),
        (3.514, 1.65, None),
        (-4.666, 0.5, 1.743997),
        (4.208, 2.04, 1.84666),
        (-21.18, d10, None),  # 10
        (0.0, 0.9, None),
        (3.835, 2.4, 1.583126),
        (-205.544, 0.13, None),
        (5.533, 0.55, 1.84666),
        (3.395, d15, None),  # 15
        (5.623, 2.35, 1.583126),
        (-4.457, 0.5, 1.84666),
        (-11.017, d18, None),
        (0.0, 2.81, 1.51633),
        (0.0, d20, None),  # 20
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
