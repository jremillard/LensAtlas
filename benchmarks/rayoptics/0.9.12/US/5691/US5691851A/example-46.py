"""Zoom lens, 10 elements, 29 to 101 mm, f/3.26 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d10, d14, d18
    1: (8.18, 2.2, 3.31, 15.48, 8.104776),
    2: (5.77, 5.2, 2.79, 6.89, 29.491118),
    3: (1.13, 12.29, 0.52, 1.01, 65.233281),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.618e-09, -1.654e-08, 1.046e-11),
    5: (0.0, -8.775e-06, 2.009e-08, 0.0),
    14: (0.0, 2.651e-05, 2.72e-08, 0.0),
    18: (0.0, -1.017e-05, 6.138e-09, 2.72e-11),
}  # fmt: skip


def rows(d4, d7, d10, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-347.24, 1.3, 1.77249),  # 1
        (17.69, 3.12, None),
        (21.95, 2.7, 1.80518),
        (45.05, d4, None),
        (17.25, 1.0, 1.80518),  # 5
        (11.74, 5.7, 1.48749),
        (-26.86, d7, None),
        (-18.37, 1.0, 1.71999),
        (55.71, 2.0, 1.68893),
        (-36.03, d10, None),  # 10
        (0.0, 1.5, None),
        (74.83, 1.1, 1.84665),
        (27.5, 3.9, 1.58312),
        (-18.57, d14, None),
        (-50.63, 2.2, 1.84665),  # 15
        (-30.58, 5.07, None),
        (-21.09, 1.5, 1.77249),
        (64.43, d18, None),  # 18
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
