"""Projection lens with variable focal length, 7 elements, 1 mm, f/2.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d7, d13, d17
    1: (1.726, 0.133, 0.076, 0.001582239),
    2: (1.246, 0.319, 0.37, 0.00171567),
    3: (1.726, 0.119, 0.09, 0.001555462),
    4: (1.246, 0.3, 0.389, 0.001467123),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 0.041975, 0.17138, -0.12254, -0.26551, 0.076985, 0.58373, -0.63763, 0.20206),
    2: (0.0, 0.055966, 0.11941, -0.28023, 0.1348, -0.28184, 0.057547, 0.36861, -0.31856),
}  # fmt: skip


def rows(d2, d7, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-12.726, 0.096, 1.497),  # 1
        (1.04, d2, None),
        (3.34, 0.225, 1.804),
        (-5.937, 0.807, None),
        (0.0, 0.954, None),  # 5
        (63.755, 0.126, 1.7725),
        (-2.139, d7, None),
        (-1.079, 0.06, 1.8467),
        (8.849, 0.064, None),
        (-1.613, 0.329, 1.804),  # 10
        (-1.276, 0.268, None),
        (-33.242, 0.251, 1.497),
        (-1.535, d13, None),
        (2.434, 0.229, 1.7292),
        (-14.462, 0.764, None),  # 15
        (0.0, 1.327, 1.5163),
        (0.0, d17, None),  # 17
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
