"""Zoom lens, 14 elements, 20.5 to 34 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d13, d17, d26
    1: (19.64565, 3.52598, 1.3, 9.03027, 39.076379),
    2: (13.03788, 7.52908, 3.48108, 6.84919, 41.680408),
    3: (7.41693, 9.88906, 5.93295, 4.39732, 44.940357),
    4: (1.0609, 10.32421, 8.33028, 2.0, 50.858967),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.0841e-06, 7.804e-09, -1.3893e-11, 2.1905e-14),
}  # fmt: skip


def rows(d8, d11, d13, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (42.9194, 2.5, 1.77279),  # 1
        (18.7365, 12.6821, None),
        (-82.5205, 2.0, 1.78797),
        (43.4952, 3.4977, None),
        (-238.6736, 2.7663, 1.75692),  # 5
        (-83.8838, 0.2, None),
        (38.0192, 3.5274, 1.75692),
        (77.9821, d8, None),
        (48.0044, 1.2, 1.71736),
        (24.7177, 9.0251, 1.5186),  # 10
        (-58.6904, d11, None),
        (40.7663, 2.7567, 1.713),
        (118.4476, d13, None),
        (0.0, 2.0, None),
        (-40.4319, 1.2, 1.7481),  # 15
        (28.4761, 3.272, 1.80518),
        (189.1119, d17, None),
        (57.0051, 3.7547, 1.65844),
        (-58.5179, 1.5, None),
        (56.2881, 2.0, 1.7847),  # 20
        (27.4966, 1.8584, None),
        (117.3432, 2.913, 1.79668),
        (-113.2325, 0.2, None),
        (618.0544, 5.9171, 1.6228),
        (-19.9986, 1.7, 1.86074),  # 25
        (-51.7194, d26, None),  # 26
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
print(json.dumps(out))
