"""Zoom lens, 10 elements, 6.69 to 50.5 mm, f/1.41 to 2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d22
    1: (1.0, 13.67, 2.346, 1.97, 0.100293),
    2: (8.171, 6.499, 6.432, 5.055, 0.100171),
    3: (13.67, 1.0, 13.257, 3.73, 0.099565),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00015301, -6.7446e-07, -2.4058e-09),
    17: (0.0, -0.00018993, -1.2992e-06, 2.9264e-08),
}  # fmt: skip


def rows(d5, d10, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (59.4691, 1.0, 1.78472),  # 1
        (21.8328, 6.1, 1.6223),
        (-57.8586, 0.15, None),
        (21.2244, 3.4, 1.60311),
        (62.7365, d5, None),  # 5
        (423.1262, 0.9, 1.713),
        (9.8997, 2.1034, None),
        (-9.8497, 0.8, 1.713),
        (7.8847, 3.0, 1.84666),
        (34.1287, d10, None),  # 10
        (0.0, 1.5, None),
        (10.3918, 4.5, 1.713),
        (-39.9378, 0.2, None),
        (10.2201, 3.5, 1.713),
        (-88.8859, 0.9773, 1.78472),  # 15
        (5.6142, d16, None),
        (8.7523, 4.2, 1.48749),
        (-30.6853, d18, None),
        (0.0, 5.1, 1.54771),
        (0.0, 1.21, None),  # 20
        (0.0, 0.6, 1.48749),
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
