"""Zoom lens, 6 elements, 3.6 to 12 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.18  # no value depends on it

POSITIONS = {  # d2, d6, d7, d13, d18
    1: (0.8, 10.5558, 6.2418, 1.6065, 0.9981051),
    2: (7.2807, 4.0751, 4.5142, 3.3341, 0.9980932),
    3: (10.3558, 1.0, 1.0, 6.8483, 0.9980939),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00074939, 7.8345e-06, -2.8126e-06),
    8: (0.0, -0.00045665, 3.5705e-06, -1.036e-06),
    12: (0.0, -0.0010513, -0.00011837, 5.9421e-06),
}  # fmt: skip


def rows(d2, d6, d7, d13, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (19.8752, 2.0, 1.48749),  # 1
        (123.5203, d2, None),
        (59.3562, 0.8, 1.7725),
        (3.857, 2.395, None),
        (-24.9968, 2.13, 1.80518),  # 5
        (-13.7018, d6, None),
        (0.0, d7, None),
        (5.6016, 3.915, 1.6691),
        (-9.9579, 0.5, None),
        (-8.6062, 0.75, 1.80518),  # 10
        (16.2769, 1.647, None),
        (24.7101, 1.2, 1.6691),
        (-14.1635, d13, None),
        (0.0, 2.9, 1.51633),
        (0.0, 1.6, 1.54771),  # 15
        (0.0, 1.0, None),
        (0.0, 0.75, 1.51633),
        (0.0, d18, None),  # 18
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
