"""Zoom lens, 12 elements, 4.55 to 104.57 mm, f/3.1 to 7.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d19, d21, d23
    1: (0.32, 16.82, 3.54, 2.37, 5.25),
    2: (13.23, 5.07, 10.45, 7.05, 3.06),
    3: (26.71, 0.54, 9.65, 15.19, 1.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 1.2863e-05, 1.4461e-05, -2.6736e-06, 7.3167e-08),
    10: (0.0, -7.6007e-05, 1.2804e-05, -2.052e-06, 6.3399e-08),
    14: (0.0, -0.00026473, 1.3257e-05, -1.5481e-06, 4.7987e-08),
    15: (0.0, 0.00030059, 1.5872e-05, -2.0781e-06, 7.2991e-08),
    22: (0.0, 3.5939e-05, -3.2962e-05, 1.4721e-06, -2.9151e-08),
    23: (0.0, 0.000299, -4.04e-05, 1.63e-06, -2.87e-08),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (45.63, 1.0, 1.91082),  # 1
        (25.376, 0.1, None),
        (26.504, 3.35, 1.497),
        (-202.144, 0.15, None),
        (20.762, 2.72, 1.497),  # 5
        (103.805, d6, None),
        (67.214, 0.4, 1.883),
        (5.625, 3.0, None),
        (-9.891, 0.45, 1.74156),
        (31.018, 0.36, None),  # 10
        (20.004, 1.45, 1.94595),
        (-48.069, d12, None),
        (0.0, 0.66, None),
        (7.119, 2.7, 1.58313),
        (-57.504, 0.94, None),  # 15
        (22.237, 0.84, 1.90366),
        (5.353, 0.01, 1.56384),
        (5.353, 2.4, 1.51633),
        (-10.877, d19, None),
        (-31.402, 0.4, 1.51633),  # 20
        (9.037, d21, None),
        (19.309, 2.5, 1.4971),
        (-12.531, d23, None),
        (0.0, 0.3, 1.51633),
        (0.0, 0.4, None),  # 25
        (0.0, 0.5, 1.51633),
        (0.0, 0.53, None),  # 27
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
