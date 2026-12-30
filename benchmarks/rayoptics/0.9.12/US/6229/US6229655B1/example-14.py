"""Zoom lens, 8 elements, 5.4 to 13.5 mm, f/2.08 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d13, d17, d19
    1: (9.731, 1.0, 2.914, 3.014561),
    2: (5.843, 5.31, 2.385, 3.005991),
    3: (1.5, 15.247, 0.717, 3.01072),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00028799, 4.0089e-06, 1.4823e-07),
    12: (0.0, -0.00062816, -2.2891e-05, 4.2945e-07),
    15: (0.0, 0.0006013, -4.2374e-06, 1.1268e-08),
}  # fmt: skip


def rows(d6, d13, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (14.018, 0.65, 1.74388),  # 1
        (6.286, 1.79, None),
        (17.191, 1.4, 1.5251),
        (5.77, 0.907, None),
        (6.726, 1.953, 1.84666),  # 5
        (10.531, d6, None),
        (0.0, 1.5, None),
        (6.489, 1.774, 1.85),
        (52.968, 0.665, None),
        (-31.304, 0.6, 1.77185),  # 10
        (6.642, 0.4, None),
        (11.19, 2.101, 1.5251),
        (-9.334, d13, None),
        (-10.861, 1.2, 1.5834),
        (16.708, 0.1, None),  # 15
        (12.354, 2.934, 1.84353),
        (-10.876, d17, None),
        (0.0, 3.4, 1.54426),
        (0.0, d19, None),  # 19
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
