"""Zoom lens, 10 elements, 5.32 to 15.31 mm, f/2.57 to 4.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d10, d19, d25
    1: (0.705, 15.694, 1.012, 1.193463),
    2: (2.674, 7.284, 8.099, 1.196685),
    3: (5.02, 2.389, 16.776, 1.201838),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.00024300932, 1.2866981e-06, -1.4751465e-07, 2.4307973e-09),
    8: (0.0, -0.0005527701, -1.8402576e-05, 3.0852912e-07, -5.352765e-08),
    19: (0.0, 0.00035883267, 2.6263261e-05, -1.0573402e-06, 1.2294987e-07),
    20: (0.0, 8.9103677e-05, 2.0305702e-06, 7.9507607e-07, -5.7337556e-09),
    21: (0.0, 0.00086468435, -8.8834146e-06, 4.790794e-06, 5.5713045e-09),
}  # fmt: skip


def rows(d6, d10, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (18.175, 0.8, 1.84666),  # 1
        (7.752, 3.518, None),
        (0.0, 10.4, 1.84666),
        (0.0, 0.32, None),
        (33.875, 3.258, 1.64769),  # 5
        (-13.427, d6, None),
        (-11.99, 1.5, 1.522),
        (5.162, 2.028, None),
        (9.886, 5.0, 1.71736),
        (26.076, d10, None),  # 10
        (0.0, 0.8, None),
        (19.398, 4.0, 1.84666),
        (10.989, 1.288, None),
        (11.847, 3.345, 1.48749),
        (-15.384, 0.2, None),  # 15
        (6.545, 4.078, 1.48749),
        (9.418, 0.01, 1.514),
        (9.418, 1.2, 1.84666),
        (6.401, d19, None),
        (6.009, 2.66, 1.522),  # 20
        (6.183, 6.66, None),
        (0.0, 1.5, 1.5168),
        (0.0, 0.7, None),
        (0.0, 0.75, 1.5168),
        (0.0, d25, None),  # 25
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
