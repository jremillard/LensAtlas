"""Zoom lens, 13 elements, 1 to 7.6 mm, f/1.45 to 1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d24
    1: (0.21, 2.65, 1.17, 1.930613),
    2: (2.69, 1.3, 1.01, 2.089587),
    3: (4.35, 0.4, 1.61, 1.485029),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -0.03507, 0.0053129, -0.0089712),
}  # fmt: skip


def rows(d5, d10, d15, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (10.079, 0.226, 1.80518),  # 1
        (4.786, 0.905, 1.51633),
        (-33.682, 0.037, None),
        (4.638, 0.641, 1.65844),
        (20.641, d5, None),  # 5
        (9.579, 0.132, 1.8061),
        (1.124, 0.455, None),
        (-1.667, 0.132, 1.51742),
        (1.667, 0.396, 1.80518),
        (-8.681, d10, None),  # 10
        (0.0, 0.283, None),
        (2.156, 0.132, 1.80518),
        (1.626, 0.247, None),
        (1.4703, 0.415, 1.58313),
        (2.288, d15, None),  # 15
        (7.57, 0.132, 1.84666),
        (2.883, 0.185, None),
        (14.84, 0.603, 1.51633),
        (-2.613, 0.028, None),
        (3.064, 0.83, 1.60311),  # 20
        (-2.766, 0.132, 1.84666),
        (-3.696, 0.566, None),
        (0.0, 0.754, 1.51633),
        (0.0, d24, None),  # 24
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
