"""Zoom lens, 11 elements, 6.38777 to 62.7011 mm, f/2.8 to 3.716. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d10, d11, d17, d19
    1: (0.85, 23.55354, 5.0765, 4.17463, 4.87409),
    2: (12.94104, 11.46231, 0.96535, 5.42065, 7.73933),
    3: (22.20362, 2.2, 0.8, 10.91449, 2.41065),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.958, 7.5172e-05, 2.9092e-07, -4.4597e-09, 0.0),
    18: (-0.0061, -0.00017402, -1.4408e-05, 5.6345e-07, -4.2084e-09),
    19: (29.8544, -5.5146e-05, -1.2498e-05, 2.8008e-07, 1.3134e-08),
}  # fmt: skip


def rows(d5, d10, d11, d17, d19):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (44.9186, 1.8, 1.84666),  # 1
        (29.2256, 6.7, 1.48749),
        (-256.3779, 0.1, None),
        (25.1547, 4.1, 1.618),
        (74.2475, d5, None),  # 5
        (87.3958, 1.1, 1.883),
        (8.2457, 4.3, None),
        (-22.1978, 0.85, 1.51633),
        (10.9872, 3.2, 1.84666),
        (67.0434, d10, None),  # 10
        (0.0, d11, None),
        (8.8629, 2.5, 1.6935),
        (-9.8254, 0.7, 1.801),
        (-31.7314, 0.15, None),
        (7.8387, 2.3, 1.497),  # 15
        (-57.4149, 1.0, 1.834),
        (5.1149, d17, None),
        (13.5959, 2.7, 1.58913),
        (-29.987, d19, None),
        (0.0, 1.2, 1.51633),  # 20
        (0.0, 1.1, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.2006, None),  # 24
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
