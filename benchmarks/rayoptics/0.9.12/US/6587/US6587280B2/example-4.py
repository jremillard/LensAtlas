"""Zoom lens, 10 elements, 1 to 9.68 mm, f/1.66 to 2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d15, d18, d22
    1: (0.12, 1.44, 0.28, 1.03, 1.38, 0.040106),
    2: (1.39, 0.35, 0.81, 0.64, 1.77, 0.035584),
    3: (2.86, 0.15, 0.17, 1.29, 1.12, 0.030995),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (2.83999, 0.255367, 0.219716, 0.663025, 4.70262, 0.2947),
    12: (-1.68108, 0.0195852, 0.0112294, -0.0018817, 0.00492681, 0.0),
    13: (-7.08793, 0.00538005, 0.0105589, 0.0111056, -0.00216706, 0.0),
    16: (-11.4258, 0.0492182, -0.0245048, -0.0269229, -0.0126753, 0.0504958),
}  # fmt: skip


def rows(d5, d10, d11, d15, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (8.008, 0.19, 1.84666),  # 1
        (3.796, 0.86, 1.696797),
        (-27.09, 0.04, None),
        (3.283, 0.56, 1.696797),
        (7.138, d5, None),  # 5
        (5.166, 0.12, 1.882997),
        (0.897, 0.45, None),
        (-1.169, 0.27, 1.66532),
        (1.387, 0.33, 1.84666),
        (-179.4, d10, None),  # 10
        (0.0, d11, None),
        (1.288, 0.83, 1.583126),
        (-4.006, 0.04, None),
        (1.914, 0.13, 1.92286),
        (1.255, d15, None),  # 15
        (2.524, 0.55, 1.583126),
        (-2.035, 0.12, 1.92286),
        (-3.009, d18, None),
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
