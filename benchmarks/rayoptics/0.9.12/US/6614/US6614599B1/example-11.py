"""Zoom lens, 8 elements, 2.635 to 7.62 mm, f/2.31 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.13  # no value depends on it

POSITIONS = {  # d6, d14
    1: (9.05, 0.6),
    2: (3.73, 3.5),
    3: (0.6, 8.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.00263379, -2.53552e-05, -9.03111e-06, -3.56959e-08),
    8: (0.0, -0.0012832, -2.03529e-05, -6.7696e-07, -1.22132e-08),
    15: (0.0, -0.00123704, 0.000172577, -2.38467e-05, 1.22142e-06),
}  # fmt: skip


def rows(d6, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (12.619, 0.57, 1.6968),  # 1
        (4.093, 2.07, None),
        (15.51, 0.42, 1.7859),
        (4.063, 1.5, None),
        (8.342, 1.27, 1.80518),  # 5
        (61.897, d6, None),
        (0.0, 0.42, None),
        (5.236, 2.36, 1.60311),
        (-11.121, 0.3, None),
        (5.726, 2.08, 1.61272),  # 10
        (-6.055, 0.3, 1.74077),
        (2.955, 2.06, None),
        (9.461, 0.61, 1.60342),
        (10391.82, d14, None),
        (6.809, 1.07, 1.56384),  # 15
        (-29.066, 2.38, None),  # 16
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
