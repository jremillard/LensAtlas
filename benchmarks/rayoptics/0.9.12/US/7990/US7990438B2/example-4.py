"""Zoom lens, 6 elements, 7.53 to 21.64 mm, f/2.88 to 4.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.38  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (14.53, 4.2, 3.59),
    2: (5.73, 4.8, 6.48),
    3: (0.93, 5.98, 11.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-3.87, 0.00141073, -2.69982e-05, 5.40138e-07, -3.54775e-09),
    6: (-4.078, 0.00418707, -0.000193051, 1.49474e-05, -5.15576e-07),
    9: (0.544, 0.00386999, 4.32859e-05, 4.91914e-05, 1.74369e-07),
    10: (0.0, -0.000191072, 2.67762e-05, -2.37736e-06, 9.64213e-08),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-161.991, 0.9, 1.80495),  # 1
        (6.913, 0.99, None),
        (8.642, 2.0, 2.00069),
        (16.041, d4, None),
        (0.0, -0.63, None),  # 5
        (4.954, 1.96, 1.8058),
        (1516.267, 1.23, 1.84666),
        (5.425, 1.82, 1.58233),
        (9.657, d9, None),
        (7.546, 1.53, 1.53113),  # 10
        (10.842, d11, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.44, None),  # 15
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
