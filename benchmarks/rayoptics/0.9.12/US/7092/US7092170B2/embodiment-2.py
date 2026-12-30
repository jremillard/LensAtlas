"""Zoom lens, 7 elements, 8.068 to 23.275 mm, f/2.77 to 5.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (18.96, 5.52, 3.79),
    2: (8.95, 12.09, 2.77),
    3: (2.0, 21.96, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.661, -1.18095e-05, -5.16857e-07, -8.68102e-10, -3.63804e-11),
    6: (7.386, -0.000588389, -1.77024e-05, 2.94038e-10, -1.44443e-08),
    7: (-35.173, -0.000316877, -9.1237e-06, 1.33506e-07, -2.25341e-10),
    12: (0.0, -0.000133259, -1.89869e-05, 1.62043e-06, -1.96646e-07),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.5, 1.77377),  # 1
        (6.812, 2.2, None),
        (12.179, 2.35, 1.90367),
        (40.524, d4, None),
        (0.0, 0.8, None),  # 5
        (14.507, 2.12, 1.7433),
        (-37.838, 0.1, None),
        (5.549, 2.04, 1.48749),
        (11.872, 1.13, 1.80518),
        (4.276, 1.28, None),  # 10
        (98.456, 1.86, 1.51633),
        (-27.195, d12, None),
        (27.602, 1.97, 1.60311),
        (-31.375, d14, None),
        (0.0, 0.95, 1.54771),  # 15
        (0.0, 0.55, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.8, None),  # 18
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
