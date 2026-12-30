"""Zoom lens, 11 elements, 3.01 to 69.075 mm, f/1.688 to 3.378. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.15  # no value depends on it

POSITIONS = {  # d5, d10, d14, d17, d19
    1: (0.7, 21.74, 8.12, 2.0, 3.795235),
    2: (16.949, 5.491, 2.49, 7.63, 3.802223),
    3: (20.341, 2.099, 8.12, 2.0, 3.846249),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-11.7995, -0.00220951, 0.000133194, -1.25908e-05, 5.36379e-07),
    11: (0.66449, -0.000312933, -2.19407e-06, 2.99348e-07, -5.45227e-09),
    12: (0.68418, 0.000494313, 2.82004e-06, 4.37043e-07, -8.94886e-09),
    15: (-0.87201, 4.78208e-05, -8.02361e-06, 2.23438e-06, -1.34988e-07),
    17: (-66.1994, -0.00116522, 6.85576e-05, -9.23566e-07, -1.35439e-07),
}  # fmt: skip


def rows(d5, d10, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (37.31, 0.8, 1.80518),  # 1
        (20.08, 5.05, 1.58913),
        (-277.05, 0.15, None),
        (18.82, 2.75, 1.60311),
        (51.75, d5, None),  # 5
        (51.75, 0.6, 1.805),
        (4.37, 2.71, None),
        (-8.59, 0.8, 1.60602),
        (5.51, 2.2, 1.80518),
        (71.99, d10, None),  # 10
        (8.42, 3.7, 1.60602),
        (-10.17, 0.2, None),
        (-15.57, 0.6, 1.58387),
        (15.57, d14, None),
        (9.6, 0.6, 1.58387),  # 15
        (4.64, 2.7, 1.49178),
        (-18.52, d17, None),
        (0.0, 2.8, 1.51633),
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
