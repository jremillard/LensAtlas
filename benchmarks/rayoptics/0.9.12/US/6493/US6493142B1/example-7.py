"""Zoom lens, 8 elements, 30.85 to 87.51 mm, f/4.6 to 10.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d16
    1: (10.73, 7.092173),
    2: (4.0, 33.292868),
    3: (2.07, 54.607442),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 9.10933e-05, 3.2038e-07, 7.55474e-09, -9.34064e-12),
}  # fmt: skip


def rows(d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (12.624, 1.59, 1.517417),  # 1
        (76.282, 0.65, None),
        (-18.918, 1.5, 1.772499),
        (17.721, 0.56, None),
        (510.668, 2.63, 1.568832),  # 5
        (-17.073, 0.2, None),
        (82.404, 2.1, 1.51633),
        (-15.085, 0.9, 1.834),
        (-31.508, 1.02, None),
        (0.0, 1.0, None),  # 10
        (59.883, 2.2, 1.48749),
        (-15.155, d12, None),
        (-152.914, 2.36, 1.58306),
        (-45.472, 4.68, None),
        (-9.138, 1.2, 1.712995),  # 15
        (-58.471, d16, None),  # 16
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
