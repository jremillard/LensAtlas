"""Zoom projection lens, 15 elements, 15.9 to 30.79 mm, f/2.29 to 3.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d11, d15, d26, d30
    1: (1.31, 4.49, 25.7, 34.0, 0.5107504),
    2: (6.55, 3.88, 12.02, 43.04, 0.5293556),
    3: (4.05, 3.5, 0.81, 57.14, 0.5485576),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.104, 4.0249e-05, -1.1215e-07, 1.36182e-09, -8.48919e-12, 2.81461e-14),
    21: (19.294, 2.01995e-05, 1.93143e-09, 1.27263e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d15, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (114.271, 2.2, 1.48749),  # 1
        (0.0, d2, None),
        (93.412, 2.0, 1.8061),
        (14.595, 5.65, None),
        (-28.314, 1.96, 1.834),  # 5
        (48.383, 4.89, 1.69895),
        (-21.672, 1.24, None),
        (-14.846, 1.5, 1.7859),
        (-38.848, 0.2, None),
        (0.0, 2.69, 1.68893),  # 10
        (-33.689, d11, None),
        (-15.387, 1.4, 1.51823),
        (-22.337, 0.2, None),
        (0.0, 2.09, 1.56883),
        (-62.311, d15, None),  # 15
        (28.433, 5.5, 1.497),
        (-57.785, 0.24, None),
        (62.421, 2.5, 1.48749),
        (757.773, 5.77, None),
        (-29.495, 4.8, 1.8061),  # 20
        (-81.841, 6.23, None),
        (-118.782, 3.09, 1.67003),
        (-29.877, 0.2, None),
        (195.066, 1.4, 1.834),
        (20.006, 7.06, 1.497),  # 25
        (-38.261, d26, None),
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.66, None),
        (0.0, 3.0, 1.48745),
        (0.0, d30, None),  # 30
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
