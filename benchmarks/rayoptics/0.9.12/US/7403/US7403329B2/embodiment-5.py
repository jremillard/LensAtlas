"""Zoom lens, 8 elements, 6.002 to 14.5 mm, f/2.83 to 4.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.3  # no value depends on it

POSITIONS = {  # d8, d14, d16, d21
    1: (14.54324, 1.99997, 5.56252, 2.64284),
    2: (7.74846, 7.53021, 6.84013, 2.62311),
    3: (1.50004, 5.90077, 14.70483, 2.64285),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00036707, 3.8769e-06, -1.3374e-07),
    10: (0.0, -0.00023323, -8.7577e-07, -3.8688e-08),
    17: (0.0, -0.0002478, 1.122e-05, -3.8744e-07),
}  # fmt: skip


def rows(d8, d14, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (16.0621, 1.2, 1.8061),  # 1
        (8.3645, 2.9, None),
        (0.0, 12.5, 1.7859),
        (0.0, 0.41, None),
        (-31.2818, 1.0, 1.8061),  # 5
        (8.7365, 1.0, None),
        (14.3899, 1.82, 1.71736),
        (-24.1035, d8, None),
        (0.0, 1.0, None),
        (8.7325, 2.3, 1.8061),  # 10
        (-33.283, 0.15, None),
        (15.6487, 2.7, 1.6935),
        (-15.0, 0.8, 1.80518),
        (5.4464, d14, None),
        (16.098, 1.6, 1.48749),  # 15
        (189.4865, d16, None),
        (18.7236, 1.5, 1.6935),
        (0.0, 0.6, 1.6935),
        (0.0, 0.8, None),
        (0.0, 0.6, 1.51633),  # 20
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
