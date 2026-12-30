"""Zoom lens, 13 elements, 6.5 to 30.6 mm, f/3.65 to 5.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.33  # no value depends on it

POSITIONS = {  # d8, d13, d19, d22, d27
    1: (1.1945, 11.4032, 6.9585, 3.2125, 1.000229),
    2: (6.9917, 5.6059, 2.1658, 8.0052, 1.000391),
    3: (11.4976, 1.1001, 2.7858, 7.3851, 0.999997),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0329, 3.479e-05, 2.2566e-07, -2.1282e-09, 6.3103e-11),
    10: (1.5562, -0.0004979, 6.3851e-06, -1.5965e-06, 6.4407e-08),
    16: (-1.8998, 0.00010827, -1.4249e-06, -1.4781e-07, 4.36e-09),
    22: (0.0, 0.00011216, 3.8228e-06, -4.4883e-07, 1.4098e-08),
}  # fmt: skip


def rows(d8, d13, d19, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (50.0, 1.0, 1.84666),  # 1
        (10.6981, 2.1, None),
        (0.0, 10.5, 1.804),
        (0.0, 0.2, None),
        (63.4799, 1.8, 1.816),  # 5
        (-45.5382, 0.1, None),
        (20.036, 2.6, 1.49782),
        (-16.4521, d8, None),
        (-22.2518, 0.9, 1.816),
        (9.0739, 1.0, None),  # 10
        (-10.4412, 0.9, 1.816),
        (9.376, 1.8, 1.84666),
        (-25.5289, d13, None),
        (0.0, 0.2, None),
        (8.449, 2.2, 1.589129),  # 15
        (-20.8665, 0.1, None),
        (8.1025, 3.4, 1.49782),
        (-6.497, 0.9, 1.743997),
        (6.6331, d19, None),
        (10.6344, 0.9, 1.720467),  # 20
        (7.1416, 2.6, 1.49782),
        (-19.211, d22, None),
        (-69.2138, 3.5, 1.51633),
        (-6.0271, 0.9, 1.755199),
        (-23.9599, 3.3195, None),  # 25
        (0.0, 1.65, 1.54437),
        (0.0, d27, None),  # 27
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
