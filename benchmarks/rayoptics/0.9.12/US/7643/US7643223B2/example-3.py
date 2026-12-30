"""Folded zoom lens for flat cameras, 5.08 to 17.73 mm, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d11, d14, d19, d21
    1: (0.6, 7.94, 8.95, 2.84, 2.56),
    2: (4.28, 4.29, 4.86, 7.5, 1.96),
    3: (8.06, 0.5, 1.05, 10.49, 2.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -7.96935e-07, -5.02527e-06, 2.31046e-07, -4.67786e-09),
    6: (0.0, 8.56548e-05, -3.14941e-06, 1.50538e-07, -3.40658e-09),
    7: (0.0, -3.56844e-06, 9.98511e-07, -1.60774e-07, 0.0),
    12: (0.0, 0.00159568, 4.25525e-05, 1.09265e-05, 0.0),
    13: (0.0, 0.00214185, 6.47142e-05, 1.62205e-05, 0.0),
    15: (0.0, 0.000715811, 2.38332e-05, 8.38892e-07, 4.82105e-08),
    16: (0.0, 0.0012287, 3.94324e-05, -2.46195e-07, 2.99993e-07),
}  # fmt: skip


def rows(d6, d11, d14, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (110.793, 0.8, 2.00069),  # 1
        (10.296, 2.35, None),
        (0.0, 8.4, 1.90366),
        (0.0, 0.16, None),
        (19.319, 2.8, 1.76802),  # 5
        (-14.066, d6, None),
        (-63.073, 0.71, 1.883),
        (16.117, 0.96, None),
        (-13.958, 1.62, 1.92286),
        (-6.291, 0.7, 1.883),  # 10
        (-1134.962, d11, None),
        (7.264, 1.14, 1.55087),
        (23.042, 0.63, None),
        (0.0, d14, None),
        (7.912, 2.38, 1.55087),  # 15
        (46.701, 0.15, None),
        (7.3, 2.96, 1.883),
        (-11.443, 0.66, 2.00069),
        (4.915, d19, None),
        (9.243, 2.35, 1.497),  # 20
        (266.816, d21, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 25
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
