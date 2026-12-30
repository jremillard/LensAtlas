"""Zoom projection lens, 13 elements, 15.97 to 30.91 mm, f/2.29 to 3.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.79  # no value depends on it

POSITIONS = {  # d2, d9, d11, d22, d26
    1: (1.09, 2.42, 26.96, 34.0, 0.5883912),
    2: (6.6, 2.6, 12.32, 42.94, 0.7128256),
    3: (4.1, 2.6, 0.79, 56.98, 0.9621317),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.366799, 3.57742e-05, -9.69716e-08, 1.22464e-09, -7.21516e-12, 2.26144e-14),
    17: (5.82752, 2.98274e-05, 2.40517e-08, -3.05005e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d9, d11, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (120.312, 2.2, 1.48749),  # 1
        (-1648.705, d2, None),
        (65.167, 2.0, 1.8061),
        (13.684, 6.1, None),
        (-25.633, 6.5, 1.62299),  # 5
        (111.352, 2.55, 1.80518),
        (-46.875, 2.65, None),
        (-13.013, 1.4, 1.8042),
        (-21.682, d9, None),
        (-5042.333, 2.77, 1.53172),  # 10
        (-31.839, d11, None),
        (23.051, 6.26, 1.497),
        (-61.15, 0.31, None),
        (217.442, 2.0, 1.497),
        (0.0, 6.1, None),  # 15
        (-27.718, 2.0, 1.80139),
        (-63.654, 6.39, None),
        (-103.256, 3.62, 1.51823),
        (-23.716, 0.26, None),
        (685.905, 1.4, 1.801),  # 20
        (21.666, 6.93, 1.48749),
        (-34.192, d22, None),
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.66, None),
        (0.0, 3.0, 1.48745),  # 25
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
