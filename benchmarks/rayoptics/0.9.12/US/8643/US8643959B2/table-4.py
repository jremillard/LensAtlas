"""Zoom lens, 8 elements, 5.15 to 48.68 mm, f/2.74 to 6.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d10, d19, d21, d23
    1: (0.5, 23.23, 8.54, 0.5, 0.89589),
    2: (8.52, 8.32, 4.2, 6.06, 0.90235),
    3: (17.98, 0.74, 26.08, 0.31, 0.89215),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.178247, 6.06183e-05, 1.34856e-07, 5.6611e-08),
    12: (-0.84548, 0.000271785, 2.97341e-06, -2.32851e-07),
    13: (0.0, 0.000182999, -5.92472e-06, 0.0),
    20: (-26.5149, 0.00100348, -2.95398e-05, 5.05159e-07),
}  # fmt: skip


def rows(d4, d10, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.0, None),  # 1
        (26.465, 0.6, 1.92286),
        (20.266, 2.98, 1.7725),
        (132.234, d4, None),
        (-4024.505, 0.5, 1.85135),  # 5
        (7.215, 2.8, None),
        (198.088, 0.4, 1.48749),
        (14.871, 0.1, None),
        (9.715, 1.31, 1.95906),
        (16.121, d10, None),  # 10
        (0.0, -0.4, None),
        (4.823, 1.7, 1.76802),
        (3986.156, 0.2, None),
        (0.0, 0.0, None),
        (5.787, 0.45, 1.92286),  # 15
        (3.425, 1.0, None),
        (0.0, 0.0, None),
        (0.0, 1.0, None),
        (0.0, d19, None),
        (14.022, 1.64, 1.58313),  # 20
        (-63.562, d21, None),
        (0.0, 0.5, 1.51633),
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
