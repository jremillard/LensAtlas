"""Zoom lens, 12 elements, 1 to 7.6 mm, f/2.05 to 2.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d22
    1: (0.14, 2.54, 1.68, 1.860694),
    2: (2.12, 1.56, 1.49, 2.051257),
    3: (4.09, 0.58, 2.06, 1.481403),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.033497, -0.0021297, -0.0024996),
}  # fmt: skip


def rows(d5, d10, d13, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (10.092, 0.207, 1.80518),  # 1
        (4.425, 0.867, 1.51633),
        (-33.016, 0.037, None),
        (4.324, 0.66, 1.65844),
        (23.297, d5, None),  # 5
        (7.913, 0.132, 1.8061),
        (0.979, 0.395, None),
        (-1.45, 0.132, 1.51742),
        (1.45, 0.358, 1.80518),
        (-7.792, d10, None),  # 10
        (0.0, 0.283, None),
        (1.568, 0.283, 1.58313),
        (2.07, d13, None),
        (9.263, 0.132, 1.84666),
        (2.83, 0.129, None),  # 15
        (20.3984, 0.434, 1.51633),
        (-2.768, 0.028, None),
        (2.68, 0.924, 1.60311),
        (-2.361, 0.132, 1.84666),
        (-3.437, 0.566, None),  # 20
        (0.0, 0.754, 1.51633),
        (0.0, d22, None),  # 22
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
