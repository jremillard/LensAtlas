"""Zoom lens, 5 elements, 39 to 78 mm, f/4.1 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (11.6, 12.09639),
    2: (7.34, 23.35534),
    3: (1.88, 52.15292),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.6309, -0.0003043, -4.079e-06, -9.347e-09, -1.064e-11),
    4: (-0.7856, -0.0001649, -3.011e-06, 2.809e-08, 1.755e-10),
    8: (-0.7009, 4.087e-05, 4.031e-07, -3.068e-09, 3.344e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-330.236, 1.5, 1.6175),  # 1
        (44.061, 0.3, None),
        (20.849, 3.2, 1.58518),
        (17.251, 2.35, None),
        (71.943, 3.2, 1.5186),  # 5
        (-10.925, 2.2, None),
        (0.0, d7, None),
        (-38.225, 2.3, 1.58518),
        (-20.408, 4.25, None),
        (-11.063, 1.5, 1.717),  # 10
        (-56.855, d11, None),  # 11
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
