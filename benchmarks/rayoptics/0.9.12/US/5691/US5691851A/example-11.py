"""Zoom lens, 13 elements, 30 to 100 mm, f/3.7 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d10, d19, d23
    1: (1.1, 9.98, 3.08, 12.75, 6.548754),
    2: (4.14, 6.94, 12.15, 5.14, 26.2462),
    3: (9.2, 1.87, 22.63, 1.94, 47.81094),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (3.13, 4.79e-05, 2.18e-07, 1.05e-10),
    22: (0.0, 1.69e-05, 7.54e-08, -9.87e-11),
}  # fmt: skip


def rows(d2, d5, d10, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-156.75, 2.5, 1.48749),  # 1
        (-61.45, d2, None),
        (-76.43, 2.0, 1.76182),
        (-43.96, 1.3, 1.63854),
        (36.02, d5, None),  # 5
        (28.46, 1.0, 1.84666),
        (20.87, 2.8, 1.48749),
        (2361.46, 0.3, None),
        (34.03, 2.0, 1.60311),
        (699.53, d10, None),  # 10
        (0.0, 1.5, None),
        (-17.52, 0.87, 1.64769),
        (-114.73, 2.0, None),
        (-358.48, 0.7, 1.48749),
        (50.31, 1.8, 1.84666),  # 15
        (-38.06, 4.97, None),
        (37.7, 1.1, 1.84666),
        (14.09, 5.9, 1.58313),
        (-23.75, d19, None),
        (-20.64, 3.2, 1.84666),  # 20
        (-17.2, 4.0, None),
        (-16.56, 1.7, 1.7725),
        (253.94, d23, None),  # 23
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
