"""Zoom lens, 8 elements, 5.6 to 16.8 mm, f/2.8 to 5.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d11, d13
    1: (12.6672, 3.0, 3.0928),
    2: (7.0869, 4.1455, 7.5276),
    3: (2.0, 7.6837, 9.0763),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00035644, -9.242e-07, 0.0),
    7: (0.0, -0.00025223, -4.8904e-06, -4.5376e-08),
    11: (0.0, 0.000719, 3.9484e-06, 8.4844e-07),
    15: (0.0, 0.0013799, -2.3288e-05, 5.4928e-07),
}  # fmt: skip


def rows(d5, d11, d13):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-12.52, 8.3, 1.5091),  # 1
        (0.0, 1.58, None),
        (-9.42, 1.1, 1.744),
        (6.49, 2.58, 1.6989),
        (-27.57, d5, None),  # 5
        (0.0, 0.0, None),
        (6.84, 3.82, 1.4875),
        (-16.44, 0.1, None),
        (10.51, 1.82, 1.6204),
        (-16.81, 1.1, 1.7552),  # 10
        (17.76, d11, None),
        (28.57, 1.3, 1.6667),
        (4.68, d13, None),
        (22.61, 2.3, 1.5174),
        (-6.3, 0.44, None),  # 15
        (0.0, 1.2, 1.5163),
        (0.0, 1.34, 1.5477),
        (0.0, 0.3, None),
        (0.0, 0.75, 1.5163),
        (0.0, 1.19, None),  # 20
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
