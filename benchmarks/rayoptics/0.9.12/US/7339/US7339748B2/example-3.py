"""Zoom lens, 11 elements, 4.8 to 84.06 mm, f/2.88 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d10, d17, d20
    1: (1.0, 25.31, 4.58, 7.65),
    2: (19.85, 6.63, 9.71, 15.04),
    3: (36.05, 1.02, 36.86, 6.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (0.0, -0.000164641, -1.25273e-07, -1.52786e-07, 6.35841e-09, -1.1324e-10),
    18: (0.0, -0.000205221, -3.78968e-07, -6.13299e-08, -1.70589e-09, 0.0),
    20: (0.0, -0.000148476, 1.05013e-06, -3.01859e-07, 1.25913e-08, -2.82626e-10),
}  # fmt: skip


def rows(d5, d10, d17, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (42.148, 2.0, 1.84666),  # 1
        (29.744, 4.82, 1.497),
        (114.476, 0.1, None),
        (47.643, 3.28, 1.747989),
        (237.152, d5, None),  # 5
        (36.81, 1.1, 1.883),
        (7.432, 4.82, None),
        (-26.569, 0.9, 1.8042),
        (8.523, 3.3, 1.84666),
        (397.026, d10, None),  # 10
        (0.0, 2.47, None),
        (7.998, 2.52, 1.542054),
        (39.343, 1.43, None),
        (17.327, 0.84, 1.84666),
        (8.423, 1.38, None),  # 15
        (15.371, 2.46, 1.497),
        (-20.462, d17, None),
        (16.997, 1.93, 1.53048),
        (111.561, 1.2, 1.62017),
        (39.993, d20, None),  # 20
        (0.0, 3.5, 1.51633),
        (0.0, 1.0, None),  # 22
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
