"""Zoom lens, 13 elements, 1 to 13.73 mm, f/2.87 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d14, d21, d24, d26
    1: (0.17, 3.95, 1.48, 1.05, 1.45, 0.354312),
    2: (5.65, 0.47, 0.28, 2.1, 2.91, 0.350475),
    3: (6.6, 0.26, 0.19, 4.57, 1.4, 0.354773),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.0627526, -0.0131808, 0.00182424, -0.00873109, 0.0069011),
}  # fmt: skip


def rows(d5, d13, d14, d21, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (13.647, 0.33, 1.8061),  # 1
        (5.864, 1.02, 1.496999),
        (170.503, 0.03, None),
        (6.267, 0.76, 1.696797),
        (32.141, d5, None),  # 5
        (9.863, 0.18, 1.882997),
        (1.793, 0.46, None),
        (6.243, 0.15, 1.882997),
        (1.862, 0.58, None),
        (-4.514, 0.14, 1.8061),  # 10
        (50.598, 0.02, None),
        (3.975, 0.29, 1.92286),
        (-13.67, d13, None),
        (0.0, d14, None),
        (1.868, 0.62, 1.583126),  # 15
        (32.615, 0.41, None),
        (5.511, 0.21, 1.582673),
        (2.135, 0.04, None),
        (3.024, 0.14, 2.0033),
        (1.265, 0.39, 1.696797),  # 20
        (-9.816, d21, None),
        (4.511, 0.41, 1.754998),
        (-4.113, 0.1, 1.834),
        (27.588, d24, None),
        (0.0, 0.14, 1.51633),  # 25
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
