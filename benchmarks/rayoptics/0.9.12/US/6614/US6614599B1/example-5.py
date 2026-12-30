"""Zoom lens, 9 elements, 4.387 to 12.643 mm, f/2.42 to 4.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.22  # no value depends on it

POSITIONS = {  # d7, d15
    1: (17.82, 1.0),
    2: (7.23, 5.63),
    3: (1.0, 13.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000506617, 2.08894e-10, -1.83217e-07, -2.1221e-10),
    9: (0.0, -0.000120398, -4.22111e-06, 5.21447e-07, -1.71674e-08),
}  # fmt: skip


def rows(d7, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (20.677, 1.1, 1.6968),  # 1
        (8.565, 3.49, None),
        (37.351, 0.95, 1.816),
        (9.087, 0.1, 1.52555),
        (7.102, 3.09, None),  # 5
        (15.013, 2.2, 1.80518),
        (78.101, d7, None),
        (0.0, 0.96, None),
        (192.084, 1.47, 1.60311),
        (-12.882, 0.5, None),  # 10
        (6.097, 5.24, 1.61272),
        (-9.764, 0.5, 1.74077),
        (4.498, 2.15, None),
        (-58.594, 1.47, 1.60342),
        (-11.441, d15, None),  # 15
        (14.316, 2.75, 1.56384),
        (-18.86, 4.2, None),  # 17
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
