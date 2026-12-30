"""Zoom lens, 14 elements, 29.25 to 101 mm, f/3.6 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d10, d19, d25
    1: (8.06, 0.8, 2.6, 12.31, 4.705114),
    2: (4.58, 4.28, 11.52, 5.61, 21.68406),
    3: (0.94, 7.92, 20.99, 0.92, 48.19183),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-0.181, 8.6e-06, 9.07e-08, -1.91e-09),
}  # fmt: skip


def rows(d5, d8, d10, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (-136.48, 1.3, 1.804),  # 1
        (44.39, 0.41, None),
        (53.68, 3.0, 1.80518),
        (-226.68, 1.1, 1.66998),
        (35.15, d5, None),  # 5
        (36.05, 1.0, 1.84666),
        (22.91, 2.7, 1.48749),
        (-148.68, d8, None),
        (29.98, 2.8, 1.56873),
        (-61.97, d10, None),  # 10
        (-20.25, 0.87, 1.64769),
        (-96.09, 1.0, None),
        (0.0, 1.0, None),
        (-49.89, 0.78, 1.48749),
        (41.4, 2.1, 1.84666),  # 15
        (-42.55, 5.6, None),
        (31.32, 1.1, 1.84666),
        (12.25, 5.5, 1.58313),
        (-25.47, d19, None),
        (-31.7, 3.5, 1.84666),  # 20
        (-17.94, 0.2, None),
        (-22.1, 1.3, 1.8061),
        (-317.84, 4.89, None),
        (-18.1, 1.5, 1.7859),
        (-63.65, d25, None),  # 25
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
