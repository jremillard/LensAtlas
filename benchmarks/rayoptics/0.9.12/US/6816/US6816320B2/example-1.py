"""Zoom projection lens, 21.9 to 26.0 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9, d11, d19
    1: (2.34, 10.83, 22.03, 0.55),
    2: (1.93, 0.55, 23.98, 9.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.8094, -3.47e-06, 4.374e-09, -4.127e-11, 1.016e-13, -1.261e-17),
    18: (-1800.0, -6.56e-06, -1.646e-08, -9.565e-12, -5.385e-14, 6.152e-16),
    19: (-0.7891, 2.95e-06, -2.533e-09, 1.13e-11, -7.88e-14, 7.862e-16),
}  # fmt: skip


def rows(d7, d9, d11, d19):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (101.512, 1.65, 1.705),  # 1
        (19.804, 0.05, 1.526),
        (17.00102, 10.59, None),
        (-29.44, 1.5, 1.605),
        (267.824, 0.94, None),  # 5
        (-218.285, 3.74, 1.839),
        (-47.624, d7, None),
        (71.04, 3.49, 1.81),
        (-336.75, d9, None),
        (38.913, 5.16, 1.625),  # 10
        (-192.889, d11, None),
        (-36.254, 1.0, 1.839),
        (-65.805, 3.38, None),
        (-21.625, 1.25, 1.812),
        (499.75, 0.15, None),  # 15
        (48.671, 9.27, 1.489),
        (-24.239, 0.15, None),
        (515.19835, 4.58, 1.532),
        (-41.80602, d19, None),
        (59.309, 4.33, 1.661),  # 20
        (-192.852, 1.45, None),
        (0.0, 41.5, 1.625),
        (0.0, 2.6, 1.518),
        (0.0, 6.612946, None),  # 24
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
print(json.dumps(out))
