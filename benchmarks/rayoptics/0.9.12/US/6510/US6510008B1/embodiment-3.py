"""Zoom lens for digital cameras, 10 elements, 7.4 to 20.6 mm, f/2.04 to 2.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.37  # no value depends on it

POSITIONS = {  # d2, d7, d8, d13, d18, d20
    1: (1.0, 16.76, 7.79, 2.09, 1.88, 1.0),
    2: (11.28, 6.48, 4.16, 4.51, 3.09, 1.0),
    3: (16.26, 1.5, 1.5, 5.79, 4.46, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (1.837, -9.83431e-05, -1.02768e-06, -1.96295e-08, -2.72145e-10, -3.08581e-12),
    17: (-4.834, -9.21318e-06, 2.62554e-06, -5.38485e-08, -7.8482e-09, 2.50982e-10),
}  # fmt: skip


def rows(d2, d7, d8, d13, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (29.293, 5.0, 1.48749),  # 1
        (259.135, d2, None),
        (30.889, 1.4, 1.84666),
        (8.818, 5.09, None),
        (-36.716, 1.0, 1.48749),  # 5
        (11.215, 3.94, 1.84666),
        (62.113, d7, None),
        (0.0, d8, None),
        (15.793, 3.06, 1.58313),
        (-42.777, 0.2, None),  # 10
        (11.092, 4.13, 1.7725),
        (-267.624, 2.2, 1.84666),
        (7.095, d13, None),
        (10.808, 2.89, 1.7725),
        (80.244, 0.9, 1.60342),  # 15
        (11.546, 0.5, None),
        (14.479, 2.09, 1.7433),
        (138.428, d18, None),
        (0.0, 3.5, 1.51633),
        (0.0, d20, None),  # 20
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
