"""Zoom lens, 6 elements, 5.8 to 15.96 mm, f/2.9 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (14.56, 5.28, 0.01460611),
    2: (7.24, 9.4, 0.008981044),
    3: (2.84, 16.19, 0.01508692),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-4.9999935, 0.0033683977, -0.00019741958, -1.4767677e-05, -1.6776015e-07),
    10: (-0.8907525, 0.0036796439, 3.3159871e-05, -1.8135579e-05, -1.4023255e-07),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (289.1745, 1.0, 1.80348),  # 1
        (5.649, 2.16, None),
        (8.143, 1.83, 1.92286),
        (13.5774, d4, None),
        (0.0, 0.4, None),  # 5
        (5.572, 3.54, 1.713),
        (-5.572, 0.56, 1.6668),
        (7.1924, 0.15, None),
        (5.7845, 1.05, 1.56865),
        (7.6893, d10, None),  # 10
        (24.9237, 1.81, 1.48749),
        (-24.9237, 4.05, None),
        (0.0, 0.91, 1.5168),
        (0.0, d14, None),  # 14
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
