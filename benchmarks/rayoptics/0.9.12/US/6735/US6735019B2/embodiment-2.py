"""Eyepiece, 5 elements, 20 to 10.15 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.51  # no value depends on it

POSITIONS = {  # d2, d4, d6, d9
    1: (12.75, 11.31, 13.9, 14.0),
    2: (8.56, 21.83, 7.58, 12.0),
    3: (6.58, 29.21, 2.18, 12.0),
}

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, -5.8304e-05, 2.0668e-07),
}  # fmt: skip


def rows(d2, d4, d6, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (19.17, 11.25, 1.51633),  # 1
        (15.336, d2, None),
        (-28.452, 3.07, 1.51633),
        (21.343, d4, None),
        (19.781, 8.36, 1.49176),  # 5
        (-23.004, d6, None),
        (16.218, 8.31, 1.51633),
        (-13.202, 1.92, 1.78472),
        (-42.941, d9, None),  # 9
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
