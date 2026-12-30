"""Zoom lens for video cameras, 13 elements, 1 to 7.82 mm, f/2.85 to 2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d12, d20, d27
    1: (0.16, 3.1, 1.16, 1.107205),
    2: (2.36, 0.9, 0.44, 1.836009),
    3: (2.98, 0.28, 0.76, 1.51898),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-5.81119, 0.0251527, -0.00252475, -0.0163592, 0.0177936),
}  # fmt: skip


def rows(d5, d12, d20, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (6.53, 0.24, 1.84666),  # 1
        (3.841, 1.07, 1.48749),
        (-65.252, 0.03, None),
        (3.556, 0.62, 1.696797),
        (12.12, d5, None),  # 5
        (7.945, 0.14, 1.804),
        (0.965, 0.57, None),
        (-2.805, 0.12, 1.719995),
        (6.429, 0.09, None),
        (2.079, 0.37, 1.84666),  # 10
        (-9.838, 0.11, 1.772499),
        (3.978, d12, None),
        (0.0, 0.26, None),
        (2.598, 0.34, 1.583126),
        (20.69, 0.17, None),  # 15
        (4.831, 0.12, 1.84666),
        (2.936, 0.05, None),
        (8.228, 0.26, 1.48749),
        (-4.98, 0.48, None),
        (0.0, d20, None),  # 20
        (-6.96, 0.26, 1.603112),
        (-2.757, 0.03, None),
        (2.583, 0.5, 1.48749),
        (-2.508, 0.1, 1.84666),
        (-8.122, 0.81, None),  # 25
        (0.0, 0.69, 1.51633),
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
