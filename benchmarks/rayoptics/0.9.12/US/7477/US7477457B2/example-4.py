"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.05 to 4.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d9, d15, d17
    1: (0.72, 10.83, 2.75, 2.86),
    2: (5.37, 3.84, 8.06, 3.05),
    3: (13.24, 0.65, 10.08, 2.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000217672, -5.32946e-06, 7.95875e-08, -5.34232e-10),
    6: (0.0, 0.000120203, 2.54566e-05, -1.22695e-06, 2.02973e-08),
    9: (19.659, -0.000247017, -1.58699e-06, -1.04315e-07, 0.0),
    11: (0.0, -0.000871078, -4.22508e-07, -1.92565e-06, 3.14754e-07),
    12: (0.0, 0.000515823, 1.00484e-05, -2.824e-06, 4.47946e-07),
    16: (0.0, 6.80361e-06, 1.09868e-05, -3.72817e-07, 5.90895e-09),
}  # fmt: skip


def rows(d4, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (20.367, 0.8, 1.92286),  # 1
        (15.608, 0.29, None),
        (17.741, 3.14, 1.76802),
        (3497.716, d4, None),
        (-45.639, 0.8, 1.83481),  # 5
        (5.95, 2.73, None),
        (-255.106, 1.84, 1.92286),
        (-15.843, 0.68, 1.83481),
        (-58.807, d9, None),
        (0.0, 0.1, None),  # 10
        (5.586, 2.7, 1.58913),
        (-11.262, 0.1, None),
        (5.436, 1.38, 1.59201),
        (13.074, 0.8, 2.00069),
        (3.469, d15, None),  # 15
        (19.614, 2.07, 1.7433),
        (-26.892, d17, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.36, None),  # 21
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
