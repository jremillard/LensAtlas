"""Zoom lens, 10 elements, 6.7 to 50.44 mm, f/1.44 to 2.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d10, d17, d19, d25
    1: (0.7, 18.875, 4.812, 3.503, 0.009951),
    2: (10.815, 8.76, 2.591, 5.724, 0.01003),
    3: (18.075, 1.5, 6.626, 1.69, 0.009227),
}

ASPHERES = {  # surface: K, A4, A6
    12: (-0.4612, -1.0978e-05, -4.8118e-08),
    18: (-0.3882, -0.00022709, 4.0034e-08),
}  # fmt: skip


def rows(d5, d10, d17, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (53.9356, 1.5, 1.84666),  # 1
        (28.6454, 4.8, 1.56873),
        (-103.651, 0.15, None),
        (20.953, 3.45, 1.60311),
        (55.335, d5, None),  # 5
        (35.1277, 1.1, 1.6968),
        (7.6963, 2.9, None),
        (-9.811, 1.0, 1.60311),
        (12.3932, 2.0, 1.84666),
        (99.8484, d10, None),  # 10
        (0.0, 1.5, None),
        (13.9316, 3.5, 1.6968),
        (-51.9617, 0.2, None),
        (11.253, 2.5, 1.60311),
        (30.6895, 0.62, None),  # 15
        (-192.3609, 1.21, 1.84666),
        (11.1804, d17, None),
        (12.306, 3.3, 1.56873),
        (-20.0283, d19, None),
        (0.0, 1.0, 1.51633),  # 20
        (0.0, 0.7, None),
        (0.0, 5.86, 1.54771),
        (0.0, 1.21, None),
        (0.0, 0.6, 1.48749),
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
