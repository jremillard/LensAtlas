"""Zoom lens for a video camera, 8 elements, 7 to 21 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.36  # no value depends on it

POSITIONS = {  # d4, d8, d10, d22
    1: (0.763, 0.8, 10.593, 1.0),
    2: (6.015, 1.463, 4.679, 0.9998),
    3: (10.286, 0.8, 1.071, 0.9996),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -0.00041497, 1.2121e-05, -6.1756e-06),
    17: (0.0, 0.00087352, 1.7235e-05, 6.9742e-07),
}  # fmt: skip


def rows(d4, d8, d10, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (17.0244, 0.9, 1.84666),  # 1
        (12.5418, 0.4399, None),
        (13.7789, 4.0717, 1.6968),
        (-248.867, d4, None),
        (225.3421, 0.7, 1.6968),  # 5
        (8.9043, 1.43, None),
        (-23.7791, 0.7, 1.617),
        (9.0221, d8, None),
        (10.5428, 1.6, 1.84666),
        (32.3563, d10, None),  # 10
        (0.0, 0.8, None),
        (43.3402, 2.3, 1.72),
        (-14.7945, 0.7, None),
        (-4.5008, 0.8, 1.80518),
        (-21.7743, 0.03, None),  # 15
        (19.2085, 3.1373, 1.6935),
        (-5.5614, 10.41, None),
        (0.0, 1.2, 1.51633),
        (0.0, 3.3, 1.54771),
        (0.0, 0.375, None),  # 20
        (0.0, 0.45, 1.51633),
        (0.0, d22, None),  # 22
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
