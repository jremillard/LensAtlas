"""Zoom lens, 8 elements, 5.6 to 16.8 mm, f/2.8 to 5.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.28  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (13.1802, 3.4399, 3.4089),
    2: (6.5072, 3.9506, 9.5712),
    3: (0.1, 13.6367, 6.2923),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00053449, -3.558e-06, 3.3473e-08),
    3: (0.0, -0.00019012, 3.2872e-06, -1.0062e-07),
    8: (0.0, -0.00036453, -1.0539e-06, -5.2965e-08),
    17: (0.0, 0.0012316, -1.8396e-05, 1.9162e-07),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-12.1, 8.3, 1.5091),  # 1
        (0.0, 0.92, None),
        (-7.82, 1.1, 1.6204),
        (17.62, 1.9, None),
        (32.07, 1.62, 1.7234),  # 5
        (-20.18, d6, None),
        (0.0, 0.0, None),
        (12.55, 1.64, 1.6204),
        (-19.0, 0.78, None),
        (5.96, 2.02, 1.4875),  # 10
        (-43.51, 0.1, None),
        (18.74, 1.1, 1.7552),
        (4.11, d13, None),
        (22.73, 1.3, 1.6779),
        (9.9, d15, None),  # 15
        (13.96, 2.3, 1.4875),
        (-8.06, 0.1, None),
        (0.0, 1.2, 1.5163),
        (0.0, 1.34, 1.5477),
        (0.0, 0.3, None),  # 20
        (0.0, 0.75, 1.5163),
        (0.0, 1.19, None),  # 22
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
