"""Zoom lens of a digital camera, 12 elements, 7.697 to 33.102 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19, d21, d25
    1: (1.0, 13.637, 6.606, 4.661, 2.208, 3.090997),
    2: (7.575, 7.067, 3.358, 5.325, 5.862, 2.011314),
    3: (13.616, 1.02, 1.0, 4.438, 9.135, 1.960594),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.282, -3.799e-06, -2.563e-09, -1.714e-10, 7.389e-13),
    6: (541.182, 6.866e-05, -7.206e-07, 2.18e-10, -2.017e-11),
    12: (-2.3, 0.0001074, -2.446e-06, 1.228e-07, -4.807e-09),
    14: (-1.588, -8.454e-05, 8.975e-07, -4.394e-08, 6.855e-10),
    20: (-1.184, -3.805e-05, -2.098e-06, 8.476e-08, -1.03e-09),
}  # fmt: skip


def rows(d5, d10, d13, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (47.161, 1.2, 1.84666),  # 1
        (23.691, 1.839, 1.62041),
        (38.33, 0.1, None),
        (18.603, 2.988, 1.72916),
        (524.119, d5, None),  # 5
        (184.692, 0.8, 1.834),
        (6.747, 2.418, None),
        (-14.187, 0.804, 1.48749),
        (9.514, 2.187, 1.80518),
        (216.27, d10, None),  # 10
        (0.0, 1.033, None),
        (11.374, 1.293, 1.48749),
        (27.483, d13, None),
        (10.783, 2.744, 1.48749),
        (-17.861, 0.108, None),  # 15
        (16.243, 1.095, 1.923),
        (13.963, 1.483, 1.487),
        (20.0, 1.318, 1.923),
        (8.652, d19, None),
        (12.261, 5.116, 1.48749),  # 20
        (442.676, d21, None),
        (0.0, 0.927, 1.54892),
        (0.0, 0.8, None),
        (0.0, 0.5, 1.5),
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
