"""Zoom lens, 9 elements, 3.76 to 10.834 mm, f/2.55 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.19  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (18.8, 0.8, 2.64),
    2: (7.81, 6.85, 1.2),
    3: (1.8, 14.09, 0.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.688, -0.000133236, -2.28141e-06, -1.99065e-16, -6.74877e-10),
    8: (-0.001, -0.000119858, -1.5506e-07, -1.4768e-07, 1.71581e-09),
    17: (0.001, -0.00065916, -4.38111e-09, -2.00709e-09, 2.22153e-16),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (53.863, 0.8, 1.58913),  # 1
        (8.727, 3.23, None),
        (13.958, 0.8, 1.58913),
        (5.417, 3.5, None),
        (10.862, 2.9, 1.84666),  # 5
        (16.667, d6, None),
        (0.0, 1.6, None),
        (32.314, 1.29, 1.801),
        (-39.109, 0.1, None),
        (6.376, 2.11, 1.7859),  # 10
        (263.101, 0.75, 1.84666),
        (5.345, 1.61, None),
        (-205.936, 1.55, 1.48749),
        (-10.013, d14, None),
        (26.276, 1.68, 1.497),  # 15
        (37.524, d16, None),
        (-77283.543, 2.36, 1.497),
        (-10.224, 1.0, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.44, 1.54771),  # 20
        (0.0, 0.5, None),
        (0.0, 0.7, 1.51633),
        (0.0, 1.2, None),  # 23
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
