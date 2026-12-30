"""Zoom lens, 12 elements, 5.77 to 65.23 mm, f/2.88 to 4.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.29  # no value depends on it

POSITIONS = {  # d5, d13, d16, d22, d26, d28
    1: (1.02, 11.76, 3.15, 6.48, 6.59, 0.489446),
    2: (6.54, 4.39, 2.21, 10.68, 10.7, 0.48019),
    3: (19.19, 1.3, 1.29, 21.79, 3.59, 0.475392),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-1.74717, 0.000157117, -1.12064e-06, -2.40064e-08, 1.03911e-09, -1.10285e-11),
    15: (-79.8741, 0.000596282, -2.05798e-05, -4.47065e-08, 3.4237e-08, 0.0),
    17: (-0.386722, -0.000250568, 1.24985e-06, 3.84261e-07, -2.34063e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d16, d22, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (29.868, 1.3, 1.805181),  # 1
        (19.946, 4.4, 1.496999),
        (999.269, 0.15, None),
        (22.877, 2.6, 1.603112),
        (87.587, d5, None),  # 5
        (-50.727, 0.65, 1.882997),
        (7.405, 2.4, None),
        (0.0, 8.8, 2.0033),
        (0.0, 0.09, None),
        (90.986, 0.55, 1.772499),  # 10
        (10.129, 0.28, None),
        (10.007, 1.45, 1.92286),
        (22.813, d13, None),
        (0.0, 0.8, None),
        (27.715, 1.0, 1.772499),  # 15
        (26.481, d16, None),
        (8.261, 2.5, 1.693501),
        (-69.979, 2.92, None),
        (28.911, 0.55, 1.84666),
        (7.357, 0.79, None),  # 20
        (29.398, 1.2, 1.603112),
        (-28.992, d22, None),
        (18.549, 2.7, 1.603112),
        (-16.317, 0.3, None),
        (-19.493, 0.55, 1.92286),  # 25
        (-33.893, d26, None),
        (0.0, 2.0, 1.51633),
        (0.0, d28, None),  # 28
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
