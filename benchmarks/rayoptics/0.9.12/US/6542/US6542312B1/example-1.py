"""Zoom lens, 10 elements, 3.745 to 52.537 mm, f/1.871 to 3.082. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d20
    1: (0.6, 14.98, 7.491, 1.009, 2.70759),
    2: (11.258, 4.322, 1.851, 6.649, 2.707635),
    3: (13.722, 1.858, 5.912, 2.588, 2.707751),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (2.16598, 0.000919843, -2.43342e-05, 0.0),
    11: (-1.01609, -0.000126963, 4.28625e-06, 8.53637e-08),
    12: (-1.99259, 0.000139183, 4.35055e-06, 1.00886e-07),
    17: (-1.69352, 0.000139165, 1.11323e-05, -9.40633e-07),
}  # fmt: skip


def rows(d5, d10, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (35.088, 0.7, 1.80518),  # 1
        (15.861, 4.2, 1.60311),
        (-169.488, 0.15, None),
        (14.758, 2.45, 1.6968),
        (46.48, d5, None),  # 5
        (48.342, 0.5, 1.806),
        (3.931, 2.02, None),
        (-6.559, 0.55, 1.66547),
        (4.179, 1.9, 1.80518),
        (-450.0, d10, None),  # 10
        (7.869, 3.25, 1.5145),
        (-14.227, 0.1, None),
        (6.937, 2.2, 1.51895),
        (-29.395, 0.5, None),
        (-50.017, 0.5, 1.80518),  # 15
        (5.348, d16, None),
        (7.419, 2.0, 1.5145),
        (-25.603, d18, None),
        (0.0, 2.6, 1.51633),
        (0.0, d20, None),  # 20
    ]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_group3"] = focal_length(build(table[10:16], first=11))
out["f_group4"] = focal_length(build(table[16:18], first=17))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
