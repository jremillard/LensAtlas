"""Zoom lens, 11 elements, 3.79 to 36.36 mm, f/1.85 to 2.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.19  # no value depends on it

POSITIONS = {  # d5, d10, d16, d19, d21
    1: (0.6, 10.45, 4.04, 2.92, 1.767603),
    2: (5.56, 5.5, 1.78, 5.18, 1.764729),
    3: (10.51, 0.54, 4.48, 2.48, 1.75983),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.75426, -0.00024665, -5.5503e-06, -2.8815e-06, -1.2889e-07),
    11: (-1.4204, 2.1544e-05, 4.4267e-06, -6.0715e-07, 2.4579e-08),
    17: (-3.8862, 0.0001416, 3.9443e-06, -9.5635e-07, 4.8923e-08),
}  # fmt: skip


def rows(d5, d10, d16, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (40.696, 1.0, 1.84666),  # 1
        (13.476, 5.2, 1.51633),
        (-56.453, 0.17, None),
        (13.46, 2.64, 1.83481),
        (70.639, d5, None),  # 5
        (67.959, 0.5, 1.883),
        (3.914, 2.0, None),
        (-6.347, 0.5, 1.58313),
        (5.624, 1.78, 1.84666),
        (357.817, d10, None),  # 10
        (9.009, 1.71, 1.8061),
        (-197.481, 0.9, None),
        (0.0, 1.9, None),
        (17.019, 0.5, 1.84666),
        (5.639, 1.88, 1.48749),  # 15
        (93.344, d16, None),
        (10.496, 2.38, 1.6691),
        (-7.875, 0.5, 1.84666),
        (-17.19, d19, None),
        (0.0, 3.6, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
