"""Zoom lens, 12 elements, 6.055 to 61.215 mm, f/2.8 to 3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d21, d23
    1: (0.62, 24.72, 3.44, 4.36, 5.57, 1.009213),
    2: (12.77, 12.1, 0.99, 4.55, 8.39, 1.004828),
    3: (23.21, 2.29, 0.94, 9.57, 2.77, 1.004122),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (1.372, -0.00021721, -2.25003e-06, 0.0),
    21: (-0.548, 0.000151758, 3.49481e-06, -1.91684e-07),
}  # fmt: skip


def rows(d5, d10, d11, d16, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (37.643, 1.2, 1.84666),  # 1
        (23.94, 6.0, 1.603),
        (119.124, 0.1, None),
        (28.996, 3.5, 1.72916),
        (79.387, d5, None),  # 5
        (35.735, 1.2, 1.83481),
        (7.639, 5.89, None),
        (-22.117, 0.9, 1.51633),
        (10.853, 3.0, 1.84666),
        (37.122, d10, None),  # 10
        (0.0, d11, None),
        (12.107, 2.5, 1.56384),
        (-21.714, 0.1, None),
        (6.922, 2.09, 1.53996),
        (10.137, 0.8, 1.84666),  # 15
        (5.676, d16, None),
        (-12.534, 0.8, 1.84666),
        (35.083, 2.5, 1.62588),
        (-22.535, 0.1, None),
        (12.691, 2.5, 1.58913),  # 20
        (-21.557, d21, None),
        (0.0, 3.5, 1.51633),
        (0.0, d23, None),  # 23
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
