"""Zoom lens, 7 elements, 6.95 to 19.82 mm, f/2.8 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.35  # no value depends on it

POSITIONS = {  # d4, d11, d13, d17
    1: (15.86, 4.96, 1.71, 2.104232),
    2: (8.6, 6.2, 5.23, 2.099385),
    3: (1.53, 2.4, 16.16, 2.101094),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00024501, -6.228e-06, 1.48644e-07, -8.12579e-09),
    6: (0.0, -6.14955e-05, -6.39531e-07, 1.80803e-06, -5.98804e-08),
    7: (0.0, 0.000131188, 1.56612e-05, 3.93817e-07, 0.0),
    14: (0.0, -0.000138609, 1.35937e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (63.193, 1.5, 1.7433),  # 1
        (6.445, 3.07, None),
        (10.523, 1.37, 1.92286),
        (15.012, d4, None),
        (0.0, 0.34, None),  # 5
        (8.697, 1.68, 1.730022),
        (-73.414, 0.23, None),
        (8.028, 1.91, 1.585982),
        (-91.083, 0.47, None),
        (-589.742, 0.91, 1.850011),  # 10
        (5.055, d11, None),
        (19.896, 1.55, 1.586021),
        (-70.648, d13, None),
        (18.366, 1.66, 1.73077),
        (100.005, 0.75, None),  # 15
        (0.0, 3.42, 1.51633),
        (0.0, d17, None),  # 17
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
