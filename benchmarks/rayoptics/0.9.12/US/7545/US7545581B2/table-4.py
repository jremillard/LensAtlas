"""Zoom projection lens, 13 elements, 15.94 to 30.92 mm, f/2.29 to 3.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d9, d21, d25
    1: (19.93, 34.02, 0.4988167),
    2: (6.85, 48.1, 0.506402),
    3: (1.0, 60.33, 0.5054338),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-5.59066, 5.06291e-05, -5.42667e-08, 4.96476e-10, -1.57532e-12, 4.85174e-15),
    16: (80.632, 4.60826e-05, 1.33836e-08, 2.38822e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (32.211, 2.0, 1.80139),  # 1
        (12.73, 5.7, None),
        (-66.233, 8.01, 1.7725),
        (34.234, 5.73, 1.80518),
        (-101.294, 3.62, None),  # 5
        (-14.523, 3.79, 1.8042),
        (-33.376, 0.2, None),
        (-1300.557, 2.75, 1.702),
        (-46.531, d9, None),
        (21.419, 6.18, 1.497),  # 10
        (-126.417, 0.2, None),
        (35.689, 4.05, 1.497),
        (-129.463, 2.16, None),
        (-50.18, 1.2, 1.7725),
        (37.226, 3.0, 1.5425),  # 15
        (-285.047, 4.42, None),
        (-150.203, 1.2, 1.8045),
        (24.526, 6.3, 1.48749),
        (-31.324, 0.23, None),
        (-224.703, 3.97, 1.497),  # 20
        (-30.731, d21, None),
        (-100.0, 3.0, 1.8061),
        (-44.0, 0.63, None),
        (0.0, 3.0, 1.48745),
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
