"""Zoom lens, 7 elements, 7.9 to 22.8 mm, f/2.88 to 5.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d10, d13, d15
    1: (16.03, 5.74, 1.87, 1.494164),
    2: (2.85, 6.11, 9.02, 1.514036),
    3: (1.54, 6.18, 11.08, 1.538767),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.63008, 0.00121282, -1.64397e-05, 3.12136e-07, -2.90239e-09),
    6: (-1.91705, -0.000112797, -2.09017e-06, -4.86205e-07, 1.33694e-08),
    11: (0.0, -0.000367767, -0.000146352, 2.15093e-05, -1.4621e-06),
}  # fmt: skip


def rows(d4, d10, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (63.389, 1.6, 1.882997),  # 1
        (6.039, 1.44, None),
        (9.501, 2.0, 1.84666),
        (26.526, d4, None),
        (0.0, 0.8, None),  # 5
        (10.55, 1.82, 1.80238),
        (133.792, 1.51, 1.92286),
        (14.577, 0.48, None),
        (8.396, 2.35, 1.48749),
        (-9.786, d10, None),  # 10
        (-6.069, 2.0, 1.68378),
        (-3.987, 0.9, 1.834807),
        (-11.791, d13, None),
        (0.0, 2.5, 1.51633),
        (0.0, d15, None),  # 15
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
