"""Zoom lens, 9 elements, 1 to 9.67 mm, f/1.66 to 2.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d21
    1: (0.14, 2.77, 1.15, 0.61, 0.842062),
    2: (2.12, 0.78, 0.52, 1.24, 0.847781),
    3: (2.5, 0.41, 1.31, 0.45, 0.832864),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-6.01551, -0.281172, -0.111985, 0.987701, -0.174141, -2.23489),
    12: (-1.60892, 0.0317184, 0.000434082, -0.00248323, -0.00018695, 0.0),
    13: (5.90854, 0.00342485, 0.0132589, -0.0136387, 0.0043338, 0.0),
    16: (-9.54777, 0.136056, -0.100685, -0.0190478, 0.123168, -0.078085),
}  # fmt: skip


def rows(d5, d10, d15, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (7.506, 0.19, 1.84666),  # 1
        (3.741, 0.98, 1.696797),
        (-38.186, 0.05, None),
        (3.371, 0.61, 1.696797),
        (8.534, d5, None),  # 5
        (4.957, 0.14, 1.882997),
        (1.116, 0.46, None),
        (-1.299, 0.26, 1.66532),
        (1.712, 0.42, 1.84666),
        (25.797, d10, None),  # 10
        (0.0, 0.22, None),
        (1.266, 0.9, 1.552324),
        (-5.872, 0.04, None),
        (2.151, 0.15, 1.84666),
        (1.168, d15, None),  # 15
        (1.855, 0.51, 1.496999),
        (-4.945, d17, None),
        (0.0, 0.44, 1.5168),
        (0.0, 0.18, 1.55232),
        (0.0, 0.21, 1.55671),  # 20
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
