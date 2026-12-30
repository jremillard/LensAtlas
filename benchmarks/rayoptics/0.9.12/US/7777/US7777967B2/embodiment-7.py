"""Zoom lens, 12 elements, 5.95 to 28.14 mm, f/2.62 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d13, d19, d22, d26
    1: (30.01, 1.0, 1.43, 3.1, 0.994103),
    2: (10.37, 2.99, 1.98, 9.44, 0.990015),
    3: (1.0, 7.83, 2.16, 22.64, 0.991286),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.000192903, -1.22795e-06, 3.57951e-09, -2.02836e-10),
    7: (0.0, -9.82733e-06, -2.63596e-07, 1.21776e-09, -2.35612e-11),
    12: (0.0, -0.000128128, -8.59852e-07, -7.26439e-09, -7.00848e-11),
    15: (0.0, 2.18288e-05, 1.01616e-06, -9.34034e-08, 4.76202e-09),
}  # fmt: skip


def rows(d6, d13, d19, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (16.978, 0.93, 1.7725),  # 1
        (8.549, 5.59, None),
        (1210.07, 1.21, 1.7725),
        (9.994, 0.8, None),
        (16.142, 2.59, 1.84666),  # 5
        (61.279, d6, None),
        (14.226, 2.03, 1.5841),
        (14.545, 0.1, None),
        (11.649, 3.99, 1.72825),
        (7.716, 3.0, 1.48749),  # 10
        (-100.0, 0.1, None),
        (9.398, 2.48, 1.5168),
        (330.01, d13, None),
        (0.0, 1.35, None),
        (37.327, 0.8, 1.607),  # 15
        (6.977, 5.32, None),
        (17.884, 2.7, 1.5168),
        (-10.0, 0.8, 1.835),
        (-58.098, d19, None),
        (16.582, 0.8, 1.48749),  # 20
        (17.198, 1.66, 1.84666),
        (47.987, d22, None),
        (0.0, 0.93, 1.54892),
        (0.0, 0.8, None),
        (0.0, 0.5, 1.5),  # 25
        (0.0, d26, None),  # 26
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
