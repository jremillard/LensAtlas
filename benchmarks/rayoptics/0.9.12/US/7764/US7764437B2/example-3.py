"""Magnifying endoscope objective, 10 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d5, d7, d8, d10, d15, d18
    1: (10.6858, 0.7322, 0.1867, 0.1121, 1.0764, 0.5203, 0.6725),
    2: (2.989, 0.4382, 0.4807, 0.8827, 0.3058, 0.5203, 0.6725),
    3: (1.6066, 0.4382, 0.4807, 0.8827, 0.3058, 0.0776, 1.1152),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-0.0002, -0.069088, 0.066822, -0.11525),
    12: (0.0001, -0.067675, 0.038385, -0.10546),
}  # fmt: skip


def rows(d5, d7, d8, d10, d15, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.2989, 1.883),  # 1
        (0.7807, 1.0028, None),
        (-4.1039, 0.2615, 1.883),
        (0.9127, 0.7174, 1.53172),
        (-1.3021, d5, None),  # 5
        (3.2132, 0.4857, 1.48749),
        (-1.4993, d7, None),
        (0.0, d8, None),
        (0.0, 0.2242, 1.883),
        (1.8768, d10, None),  # 10
        (1.7583, 0.7473, 1.43425),
        (-2.4348, 0.0747, None),
        (2.7944, 0.8892, 1.6727),
        (-0.9632, 0.2615, 1.883),
        (2.0152, d15, None),  # 15
        (1.6057, 0.9789, 1.603),
        (-1.5765, 0.2615, 1.84666),
        (-2687.0228, d18, None),
        (0.0, 2.0923, 1.5592),
        (0.0, 0.0375, None),  # 20
        (0.0, 0.2242, 1.51633),
        (0.0, 0.0, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
