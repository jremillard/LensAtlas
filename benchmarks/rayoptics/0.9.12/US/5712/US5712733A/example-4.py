"""Zoom lens, 10 elements, 1 to 16.04 mm, f/1.65 to 2.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d16, d22
    1: (0.23, 5.5, 2.88, 1.430377),
    2: (4.29, 1.44, 1.12, 3.197213),
    3: (5.44, 0.3, 2.0, 2.30937),
}

ASPHERES = {  # surface: K, A4, A6
    13: (1.586, -0.00712, -0.000589),
    20: (19.2, 0.008813, -0.0005197),
}  # fmt: skip


def rows(d5, d11, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (12.478, 0.31, 1.84666),  # 1
        (6.369, 1.26, 1.603112),
        (-42.192, 0.05, None),
        (5.185, 0.69, 1.712995),
        (11.507, d5, None),  # 5
        (9.062, 0.14, 1.804),
        (1.286, 0.57, None),
        (-2.64, 0.14, 1.696797),
        (2.64, 0.18, None),
        (2.873, 0.36, 1.84666),  # 10
        (78.984, d11, None),
        (0.0, 0.26, None),
        (4.324, 1.1, 1.583126),
        (-3.501, 0.04, None),
        (-3.84, 0.19, 1.834),  # 15
        (-7.448, d16, None),
        (2.961, 0.17, 1.84666),
        (1.708, 0.03, None),
        (1.792, 1.05, 1.583126),
        (-6.836, 0.71, None),  # 20
        (0.0, 1.03, 1.51633),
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
