"""Zoom lens, 11 elements, 5.1 to 48.7 mm, f/2.8 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d10, d15, d21, d23
    1: (0.5, 12.294, 5.668, 1.164, 2.283128),
    2: (13.189, 5.109, 1.785, 5.047, 2.280657),
    3: (22.883, 0.5, 0.2, 6.632, 2.300713),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.0002488, 6.9912e-06, -1.2045e-07, 0.0),
    7: (0.0, 0.00019486, 1.6546e-05, 6.8213e-07, 0.0),
    12: (0.0, -0.00063905, -2.0691e-05, 3.8158e-08, -1.6639e-07),
    13: (0.0, -0.00028812, -6.9833e-06, -1.3085e-06, -9.5789e-08),
    18: (0.0, -0.0047322, 0.00017987, -1.0821e-05, 2.8645e-07),
    19: (0.0, -0.0053795, 0.00020587, -1.4591e-05, 0.0),
}  # fmt: skip


def rows(d5, d10, d15, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (33.531, 0.8, 1.84666),  # 1
        (24.327, 2.746, 1.4931),
        (-368.533, 0.1, None),
        (22.561, 1.895, 1.48749),
        (55.959, d5, None),  # 5
        (58.967, 0.7, 1.7725),
        (7.392, 4.083, None),
        (-8.182, 0.6, 1.7725),
        (10.789, 1.18, 1.84666),
        (-29.369, d10, None),  # 10
        (0.0, 0.5, None),
        (5.894, 1.873, 1.60647),
        (-291.584, 0.1, None),
        (9.11, 0.5, 1.84666),
        (5.333, d15, None),  # 15
        (5.057, 2.915, 1.48749),
        (-20.386, 0.1, None),
        (7.187, 0.72, 1.84722),
        (3.624, 0.5, None),
        (4.906, 2.36, 1.48749),  # 20
        (6.236, d21, None),
        (0.0, 3.4, 1.5168),
        (0.0, d23, None),  # 23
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
