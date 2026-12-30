"""Zoom lens, 13 elements, 1 to 19.89 mm, f/1.65 to 3.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d18, d21, d26
    1: (0.22, 6.7, 0.55, 3.05, 1.246631),
    2: (5.22, 1.7, 2.27, 1.34, 1.244931),
    3: (6.63, 0.3, 0.58, 3.03, 1.227454),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    24: (-0.425591, 0.0161244, -0.00158627, -0.00144598, 0.000493025),
}  # fmt: skip


def rows(d6, d12, d18, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (15.881, 0.3, 1.846659),  # 1
        (7.848, 0.03, None),
        (8.343, 0.91, 1.603112),
        (-32.225, 0.04, None),
        (5.734, 0.71, 1.603112),  # 5
        (17.103, d6, None),
        (8.558, 0.15, 1.882997),
        (1.523, 0.53, None),
        (-2.005, 0.15, 1.804),
        (5.668, 0.21, None),  # 10
        (5.729, 0.44, 1.846659),
        (-5.729, d12, None),
        (0.0, 0.32, None),
        (149.67, 0.62, 1.719995),
        (-4.474, 0.05, None),  # 15
        (5.631, 1.21, 1.696797),
        (-2.54, 0.17, 1.846659),
        (-8.708, d18, None),
        (-3.121, 0.49, 1.846659),
        (-1.891, 0.15, 1.603112),  # 20
        (5.793, d21, None),
        (3.776, 0.15, 1.846659),
        (1.791, 1.33, 1.583126),
        (-2.525, 0.49, None),
        (0.0, 0.91, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
