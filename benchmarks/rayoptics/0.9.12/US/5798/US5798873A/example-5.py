"""Zoom lens, 6 elements, 39.1 to 58 mm, f/4.66 to 6.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (7.58, 13.068415),
    2: (5.71, 18.607941),
    3: (2.94, 30.786454),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 3.441e-05, 5.133e-07, -6.64e-09, 7.402e-11),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (13.24, 1.9, 1.57098),  # 1
        (262.2, 0.73, None),
        (-17.3, 1.2, 1.834),
        (25.06, 1.13, None),
        (181.14, 4.09, 1.51633),  # 5
        (-14.31, 0.15, None),
        (74.58, 2.15, 1.58312),
        (-22.6, 1.3, None),
        (0.0, d9, None),
        (-30.93, 1.8, 1.58306),  # 10
        (-25.21, 6.39, None),
        (-11.19, 1.2, 1.69679),
        (-54.85, d13, None),  # 13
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
