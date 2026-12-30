"""Zoom lens, 6 elements, 24 to 50 mm, f/4.3 to 8.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (5.89, 6.334985),
    2: (3.47, 13.463706),
    3: (0.71, 30.367266),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.000448262, -9.59126e-06, 8.0297e-08, -9.62809e-09, 0.0),
    10: (0.0, 0.000180532, -1.82433e-06, 3.37083e-07, -1.01739e-08, 1.10595e-10),
    11: (0.0, 4.20455e-06, 7.38218e-07, 5.30286e-09, 6.49093e-11, -4.3107e-12),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (10.457, 1.2, 1.575006),  # 1
        (13.981, 1.32, None),
        (-14.16, 0.9, 1.84666),
        (-22.659, 0.9, None),
        (0.0, 1.15, None),  # 5
        (-30.169, 1.3, 1.58306),
        (-595.838, 0.3, None),
        (20.992, 2.65, 1.518229),
        (-8.523, d9, None),
        (-30.235, 1.85, 1.58306),  # 10
        (-26.326, 4.43, None),
        (-7.275, 1.1, 1.712995),
        (-26.913, d13, None),  # 13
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
