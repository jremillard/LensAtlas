"""Zoom lens, 9 elements, 4.84 to 100.77 mm, f/3.6 to 8.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d9, d15, d17
    1: (0.06, 14.64, 3.65, 4.28),
    2: (5.04, 10.8, 9.57, 3.96),
    3: (11.53, 8.5, 15.61, 3.11),
    4: (16.83, 5.21, 19.6, 5.09),
    5: (21.12, 1.27, 24.62, 1.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.654, 1.17011e-05, -1.96762e-09, -8.17022e-12, 5.12387e-15),
    5: (0.0, -8.24711e-05, -2.76503e-06, 2.27122e-07, -3.15083e-09),
    6: (0.787, 6.34033e-05, 1.04135e-05, -1.27967e-06, 4.22656e-08),
    9: (0.0, -0.000537026, -1.90025e-05, 2.82021e-06, -1.02639e-07),
    11: (0.0, -0.000484682, 1.18845e-05, -1.28144e-06, 4.10225e-07),
    12: (0.0, 0.000884774, 3.84287e-05, -4.12823e-06, 8.33734e-07),
    16: (0.0, 9.93673e-21, 1.56889e-05, -2.27236e-07, 6.3186e-10),
    17: (0.0, 9.0906e-05, 1.6785e-05, -2.4265e-07, 0.0),
}  # fmt: skip


def rows(d4, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (47.985, 0.8, 1.92286),  # 1
        (28.243, 0.05, None),
        (21.248, 4.08, 1.7725),
        (-116.425, d4, None),
        (165.072, 0.8, 1.83481),  # 5
        (7.304, 2.03, None),
        (-91.81, 1.91, 1.94595),
        (-10.823, 0.8, 1.83481),
        (17.995, d9, None),
        (0.0, 0.3, None),  # 10
        (5.28, 2.46, 1.497),
        (-14.512, 0.28, None),
        (6.294, 1.52, 1.7725),
        (8.181, 0.8, 2.00068),
        (3.729, d15, None),  # 15
        (473.25, 3.74, 1.7433),
        (-11.842, d17, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.37, None),  # 21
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
print(json.dumps(out))
