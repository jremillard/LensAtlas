"""Zoom lens, 6 elements, 28.84 to 77.6 mm, f/4.9 to 13.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d12
    1: (2.98, 10.7, 6.510187),
    2: (4.0, 4.4, 28.62066),
    3: (2.48, 2.0, 51.30115),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 4.0636e-05, -8.9256e-07, 5.2008e-09, -2.3064e-12),
    3: (0.0, -0.00030807, -6.3835e-06, 1.6229e-07, -1.9954e-09),
    4: (0.0, -6.7946e-05, -2.7308e-06, 1.8182e-07, 0.0),
    9: (0.0, 0.00019687, -8.7015e-07, -1.4544e-08, 3.7282e-10),
    10: (0.0, 9.5491e-05, 6.2519e-07, -5.3296e-08, 5.2849e-10),
}  # fmt: skip


def rows(d2, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-34.5, 2.0, 1.52542),  # 1
        (-34.959, d2, None),
        (-51.527, 2.0, 1.58423),
        (-136.595, 0.33, None),
        (-1800.977, 4.25, 1.51633),  # 5
        (-7.175, 1.66, 1.7847),
        (-9.112, 1.0, None),
        (0.0, d8, None),
        (-104.071, 2.53, 1.58423),
        (-46.732, 4.291, None),  # 10
        (-9.2, 1.5, 1.7725),
        (-35.103, d12, None),  # 12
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
