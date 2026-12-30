"""Zoom lens, 7 elements, 7.45 to 21.39 mm, f/3.65 to 6.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.37  # no value depends on it

POSITIONS = {  # d6, d14, d18
    1: (12.59, 0.5, 0.4248908),
    2: (5.36, 4.09, 0.3145256),
    3: (1.33, 9.85, 0.119816),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    8: (0.0, 0.00055712, 0.000157559, -2.57494e-05, 7.9133e-06, -1.3626e-06, 1.59556e-07, -7.72594e-09),
    9: (0.0, 0.00110145, 0.00028665, -8.14801e-05, 2.64364e-05, -4.71727e-06, 5.00281e-07, -2.15897e-08),
    13: (0.0, -0.0102054, 0.000660497, -8.11175e-05, 3.3694e-06, 0.0, 0.0, 0.0),
    14: (0.0, -0.00965548, 0.000951602, -0.000129765, 1.28659e-05, -8.70274e-07, 3.57138e-08, -6.26776e-10),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (15.773, 1.0, 1.72824),  # 1
        (5.46, 2.27, None),
        (-23.041, 1.0, 1.6204),
        (13.489, 0.1, None),
        (9.624, 2.17, 1.80517),  # 5
        (268.499, d6, None),
        (0.0, 0.3, None),
        (6.056324, 1.9, 1.49175),
        (-24.940355, 0.1, None),
        (26.419, 1.94, 1.50324),  # 10
        (-6.716, 2.12, 1.80517),
        (-36.304, 8.98, None),
        (-58.841805, 1.0, 1.52539),
        (14.724667, d14, None),
        (0.0, 0.5, 1.51679),  # 15
        (0.0, 0.5, None),
        (0.0, 0.6, 1.51632),
        (0.0, d18, None),  # 18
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
