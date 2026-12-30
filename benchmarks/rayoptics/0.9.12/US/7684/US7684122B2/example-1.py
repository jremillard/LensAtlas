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
    1: (0.6, 10.69, 6.2, 1.51),
    2: (6.76, 4.54, 4.32, 3.39),
    3: (10.79, 0.5, 2.05, 5.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -8.79913e-05, 4.89886e-07, -3.64842e-08, 2.72077e-10),
    6: (0.0, -3.4541e-05, 6.14987e-07, -4.14321e-08, 4.54264e-10),
    12: (0.0, -0.000366208, -5.90379e-05, 9.30717e-06, -5.73359e-07),
    13: (0.0, -0.000189671, -5.64567e-05, 9.30033e-06, -5.93075e-07),
    15: (0.0, -0.00034887, -1.61544e-05, 2.48258e-06, -1.23458e-07),
}  # fmt: skip


def rows(d6, d11, d14, d17):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (79.245, 0.8, 2.00069),  # 1
        (10.737, 1.85, None),
        (0.0, 8.4, 2.0033),
        (0.0, 0.3, None),
        (15.402, 2.67, 1.76802),  # 5
        (-22.552, d6, None),
        (40.183, 0.5, 1.883),
        (7.191, 1.07, None),
        (-14.386, 0.45, 1.883),
        (8.265, 1.15, 1.92286),  # 10
        (-8422.538, d11, None),
        (9.608, 1.54, 1.62299),
        (-38.385, 1.0, None),
        (0.0, d14, None),
        (8.672, 2.61, 1.62299),  # 15
        (-6.739, 0.54, 1.92286),
        (-11.899, d17, None),
        (-44.226, 0.5, 2.0033),
        (4.235, 2.37, 1.51633),
        (9.498, 0.94, None),  # 20
        (10.761, 1.8, 1.84666),
        (-602.041, 3.88, None),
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
