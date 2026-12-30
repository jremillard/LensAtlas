"""Zoom lens, 9 elements, 6.72 to 33.14 mm, f/3.56 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.34  # no value depends on it

POSITIONS = {  # d3, d7, d11, d15, d17
    1: (0.5, 11.05, 2.45, 2.1, 4.5),
    2: (4.54, 5.13, 2.01, 7.43, 4.78),
    3: (9.73, 0.7, 0.7, 11.81, 2.19),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-11.239, -2.47152e-06, 3.12834e-07, -5.41204e-09, 3.70244e-11),
    5: (-0.768, 0.00011979, 6.25969e-06, -9.37257e-07, 2.06363e-08),
    9: (-0.006, 0.000144294, -2.03803e-06, 2.01781e-06, -3.1509e-07),
    11: (-21.383, 0.00134959, 3.07904e-05, 0.0, 0.0),
    16: (-31.633, 0.00106613, -2.412e-05, 3.76819e-07, 0.0),
}  # fmt: skip


def rows(d3, d7, d11, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (17.033, 0.8, 1.68893),  # 1
        (11.916, 4.87, 1.497),
        (-24.715, d3, None),
        (-23.678, 0.9, 1.8061),
        (4.332, 1.44, None),  # 5
        (7.263, 2.15, 1.92286),
        (14.483, d7, None),
        (0.0, 0.1, None),
        (7.741, 2.7, 1.7353),
        (-4.396, 0.7, 1.70238),  # 10
        (78.48, d11, None),
        (16.698, 1.4, 1.714),
        (-12.452, 0.2, None),
        (17.167, 0.5, 1.90366),
        (4.913, d15, None),  # 15
        (15.196, 1.5, 1.71391),
        (-94.286, d17, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.6, None),  # 21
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
