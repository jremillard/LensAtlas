"""Zoom lens, 9 elements, 28.9 to 101.49 mm, f/4.06 to 5.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d16, d20
    1: (2.33, 19.16, 3.92, 43.76502),
    2: (14.3, 8.93, 2.34, 57.58781),
    3: (28.36, 1.5, 1.26, 68.46852),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.606e-06, -1.962e-09, -1.383e-11, 2.549e-14),
    18: (0.0, 4.417e-05, 1.414e-08, 1.06e-11, 0.0),
}  # fmt: skip


def rows(d4, d10, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (45.0, 1.5, 1.84665),  # 1
        (32.33, 0.29, None),
        (33.32, 7.4, 1.71299),
        (319.48, d4, None),
        (66.32, 1.1, 1.69679),  # 5
        (12.77, 5.92, None),
        (-46.98, 1.0, 1.69679),
        (28.07, 0.12, None),
        (21.09, 2.7, 1.84665),
        (85.54, d10, None),  # 10
        (0.0, 0.4, None),
        (18.74, 3.3, 1.60311),
        (-34.45, 1.25, None),
        (-25.89, 1.0, 1.84665),
        (-234.67, 8.02, None),  # 15
        (0.0, d16, None),
        (28.6, 4.1, 1.6779),
        (-34.68, 0.12, None),
        (-92.58, 1.2, 1.77249),
        (44.71, d20, None),  # 20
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
out["f1"] = None  # this program cannot calculate it
out["f2"] = None  # this program cannot calculate it
out["f3"] = None  # this program cannot calculate it
out["f4"] = None  # this program cannot calculate it
print(json.dumps(out))
