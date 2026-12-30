"""Zoom lens, 9 elements, 5.95 to 21.15 mm, f/2.88 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d15, d19
    1: (26.23, 4.44, 1.395946),
    2: (7.43, 13.47, 1.401199),
    3: (2.15, 22.51, 1.378953),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.08887, 1.80057e-05, -1.43826e-06, 1.46413e-08, -1.52379e-10),
    10: (-0.884982, -8.76118e-05, -6.35206e-06, 3.80462e-07, -1.89851e-08),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (49.355, 1.7, 1.80238),  # 1
        (9.772, 2.04, None),
        (30.308, 1.0, 1.834807),
        (9.097, 2.27, None),
        (13.305, 2.7, 1.84666),  # 5
        (60.923, d6, None),
        (0.0, 0.8, None),
        (9.092, 2.3, 1.583126),
        (-208.866, 1.13, None),
        (10.586, 3.19, 1.72727),  # 10
        (-9.612, 0.7, 1.72825),
        (5.959, 4.24, None),
        (17.117, 0.6, 1.772499),
        (11.001, 2.03, 1.48749),
        (-48.018, d15, None),  # 15
        (22.166, 1.65, 1.581439),
        (-1220.307, 1.0, None),
        (0.0, 2.4, 1.51633),
        (0.0, d19, None),  # 19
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
