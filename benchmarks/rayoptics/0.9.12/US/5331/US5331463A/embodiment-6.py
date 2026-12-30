"""Zoom lens, 14 elements, 29.3 to 102 mm, f/4.6 to 7.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d22, d27
    1: (1.136, 15.118, 9.52227),
    2: (13.805, 6.87, 29.465749),
    3: (20.5, 0.998, 67.264687),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    25: (0.0, 3.7563e-05, 3.6933e-07, -2.7582e-09, 2.4748e-11),
}  # fmt: skip


def rows(d10, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (-60.5111, 1.25, 1.741),  # 1
        (-103.1603, 0.2, None),
        (51.3114, 2.65, 1.53172),
        (254.0371, 1.05, None),
        (-148.9276, 0.85, 1.834),  # 5
        (27.9011, 0.3, None),
        (28.5843, 4.0, 1.65844),
        (451.3443, 0.12, None),
        (47.348, 4.05, 1.6583),
        (-73.2687, d10, None),  # 10
        (-192.7657, 0.5, 1.7859),
        (11.311, 0.6696, None),
        (21.2161, 1.998, 1.7847),
        (-75.8136, 5.3056, None),
        (0.0, 3.6513, None),  # 15
        (-18.5732, 2.1356, 1.59551),
        (-19.91, 0.5046, None),
        (-31.4506, 1.5121, 1.50137),
        (-18.2746, 0.12, None),
        (75.5019, 0.85, 1.84666),  # 20
        (19.0505, 3.9996, 1.60881),
        (-17.4005, d22, None),
        (-45.2876, 3.0, 1.78472),
        (-18.7253, 2.6527, None),
        (-12.9546, 0.1, 1.52492),  # 25
        (-14.05, 1.0, 1.79952),
        (119.6924, d27, None),  # 27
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
