"""Zoom lens, 13 elements, 1 to 9.68 mm, f/1.66 to 2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d18, d22
    1: (0.13, 1.58, 1.22, 0.53, 0.8560137),
    2: (2.62, 0.37, 0.57, 1.17, 0.8565236),
    3: (3.09, 0.15, 1.35, 0.39, 0.8432784),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (2.75833, 0.275389, -0.0478234, 1.40485, 6.15468, -8.31155),
    12: (-1.42268, 0.013232, 0.00466899, 0.00296338, 0.00482698, 0.0),
    13: (-21.4049, -0.00692318, 0.00855695, 0.0125472, -2.70422e-05, 0.0),
    16: (-7.31922, 0.0345944, 0.00698642, 0.00428867, -0.0531229, 0.0564814),
}  # fmt: skip


def rows(d5, d10, d15, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (8.746, 0.2, 1.84666),  # 1
        (3.974, 0.88, 1.696797),
        (-30.436, 0.04, None),
        (3.364, 0.59, 1.696797),
        (7.362, d5, None),  # 5
        (4.873, 0.12, 1.882997),
        (0.842, 0.44, None),
        (-1.166, 0.27, 1.66532),
        (1.368, 0.35, 1.84666),
        (-15.923, d10, None),  # 10
        (0.0, 0.17, None),
        (1.319, 0.81, 1.583126),
        (-4.518, 0.04, None),
        (1.611, 0.13, 1.92286),
        (1.136, d15, None),  # 15
        (2.418, 0.6, 1.583126),
        (-1.785, 0.12, 1.92286),
        (-2.952, d18, None),
        (0.0, 0.38, 1.5168),
        (0.0, 0.15, 1.55232),  # 20
        (0.0, 0.18, 1.55671),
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
