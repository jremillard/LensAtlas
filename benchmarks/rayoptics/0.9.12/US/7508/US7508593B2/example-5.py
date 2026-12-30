"""Zoom lens, 14 elements, 6.45 to 57.45 mm, f/3.51 to 5.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d18, d25, d28
    1: (0.6, 13.07, 16.5, 4.32, 10.25),
    2: (8.12, 5.55, 8.46, 12.1, 10.46),
    3: (13.17, 0.5, 0.5, 27.56, 2.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -9.97436e-06, -3.26566e-08, 3.5939e-10, -1.94315e-12),
    10: (0.0, -0.000161569, -1.78122e-06, 5.42952e-08, -1.38762e-09),
    19: (0.0, -9.00996e-05, 1.78316e-06, -8.86379e-08, 2.07955e-09),
    20: (0.0, 6.38849e-05, 1.78689e-06, -1.0175e-07, 2.43499e-09),
    28: (0.0, 0.000175335, 1.15134e-06, 1.95726e-08, -2.0564e-09),
}  # fmt: skip


def rows(d8, d13, d18, d25, d28):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (-71.504, 1.25, 1.92286),  # 1
        (30.816, 1.48, None),
        (0.0, 18.6, 1.801),
        (0.0, 0.2, None),
        (54.499, 2.69, 1.6968),  # 5
        (-54.049, 0.2, None),
        (24.259, 3.28, 1.6935),
        (-139.447, d8, None),
        (-463.526, 1.0, 1.8061),
        (9.037, 1.06, None),  # 10
        (20.143, 0.73, 1.801),
        (9.919, 1.77, 1.92286),
        (17.476, d13, None),
        (18.014, 1.89, 1.92286),
        (-501.29, 0.35, None),  # 15
        (0.0, 1.2, None),
        (-20.502, 0.7, 1.834),
        (49.343, d18, None),
        (12.878, 3.51, 1.497),
        (-19.845, 0.2, None),  # 20
        (17.564, 2.49, 1.497),
        (-52.664, 0.3, None),
        (111.813, 2.79, 1.6968),
        (-10.822, 0.69, 1.801),
        (13.249, d25, None),  # 25
        (-48.171, 0.64, 1.834),
        (16.798, 2.8, 1.59201),
        (-12.997, d28, None),
        (0.0, 0.75, 1.51633),
        (0.0, 0.5, None),  # 30
        (0.0, 0.5, 1.51633),
        (0.0, 0.34, None),  # 32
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
