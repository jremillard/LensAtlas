"""Zoom lens, 11 elements, 5.07 to 17.4 mm, f/3.6 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17
    1: (0.6, 10.69, 6.15, 1.51),
    2: (6.76, 4.53, 4.3, 3.36),
    3: (10.79, 0.5, 2.05, 5.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -9.87397e-05, 1.15328e-06, -5.49135e-08, 6.09563e-10),
    6: (0.0, -4.24242e-05, 1.40352e-06, -6.5042e-08, 8.57412e-10),
    12: (0.0, -0.000472028, -8.04768e-05, 1.12791e-05, -7.31468e-07),
    13: (0.0, -0.000351794, -6.56639e-05, 9.41874e-06, -6.46097e-07),
    15: (0.0, -0.000387575, -1.62934e-05, 2.60691e-06, -1.30886e-07),
}  # fmt: skip


def rows(d6, d11, d14, d17):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (94.193, 0.8, 2.00069),  # 1
        (10.777, 1.9, None),
        (0.0, 8.4, 2.0033),
        (0.0, 0.3, None),
        (15.253, 2.67, 1.76802),  # 5
        (-22.635, d6, None),
        (30.598, 0.5, 1.883),
        (7.008, 1.08, None),
        (-14.944, 0.45, 1.883),
        (7.893, 1.12, 1.92286),  # 10
        (162.059, d11, None),
        (9.6, 1.54, 1.62299),
        (-37.829, 1.0, None),
        (0.0, d14, None),
        (8.474, 2.66, 1.62299),  # 15
        (-6.619, 0.54, 1.92286),
        (-11.728, d17, None),
        (-29.689, 0.5, 2.0033),
        (4.379, 2.19, 1.51633),
        (10.038, 0.97, None),  # 20
        (12.327, 1.8, 1.84666),
        (-68.566, 4.01, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),  # 25
        (0.0, 0.37, None),  # 26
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
