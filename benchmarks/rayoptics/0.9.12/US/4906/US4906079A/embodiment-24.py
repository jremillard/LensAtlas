"""Zoom lens, 8 elements, 9 to 50 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.45  # no value depends on it

POSITIONS = {  # d4, d8, d10, d19
    1: (0.2, 0.8, 45.163, 11.99997),
    2: (25.88, 11.899, 8.384, 12.0),
    3: (41.094, 2.139, 2.93, 11.99992),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-84.0968, 1.5136e-05, -3.8724e-09, -3.7223e-09),
    16: (-0.6558, -4.2179e-05, -2.5964e-07, 6.9289e-09),
}  # fmt: skip


def rows(d4, d8, d10, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (50.5344, 1.9, 1.78472),  # 1
        (32.3183, 1.2, None),
        (33.8648, 11.0, 1.6968),
        (-1865.6796, d4, None),
        (130.1436, 1.53, 1.51633),  # 5
        (14.1888, 6.12, None),
        (-21.8168, 1.53, 1.51633),
        (986.8691, d8, None),
        (79.8279, 2.68, 1.84666),
        (1469.7618, d10, None),  # 10
        (0.0, 0.5344, None),
        (18.2634, 4.853, 1.834),
        (-79.1152, 4.0255, None),
        (-16.9639, 1.5, 1.76182),
        (12.1418, 0.4003, None),  # 15
        (13.8101, 4.8887, 1.6968),
        (-11.9902, 1.0, None),
        (0.0, 5.3, 1.51633),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
