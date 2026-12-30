"""Zoom lens, 16 elements, 14 to 42 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.7  # no value depends on it

POSITIONS = {  # d4, d10, d26
    1: (0.4211, 14.1436, 13.90098),
    2: (9.7599, 9.3826, 13.90115),
    3: (15.5411, 0.5408, 13.90156),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 5.778e-06, -6.4871e-09),
    7: (0.0, -4.9441e-05, -1.9997e-07),
    14: (0.0, 7.237e-05, 6.9633e-08),
}  # fmt: skip


def rows(d4, d10, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (33.605, 7.0, 1.6516),  # 1
        (-37.417, 1.1, 1.80518),
        (-84.986, 0.2, 1.55),
        (-84.986, d4, None),
        (232.307, 0.95, 1.58913),  # 5
        (11.166, 0.2, 1.55),
        (11.166, 3.71, None),
        (-14.707, 0.95, 1.51633),
        (26.337, 2.55, 1.80518),
        (454.289, d10, None),  # 10
        (15.673, 6.4, 1.6779),
        (0.0, 0.7, 1.7552),
        (33.906, 0.2, 1.55),
        (33.906, 2.1, None),
        (0.0, 1.0, None),  # 15
        (22.363, 2.27, 1.7725),
        (-162.335, 0.2, None),
        (10.637, 2.4, 1.7725),
        (21.095, 1.03, None),
        (81.335, 1.0, 1.80518),  # 20
        (7.977, 3.2, None),
        (-11.541, 2.13, 1.7725),
        (-12.572, 0.2, None),
        (20.38, 1.8, 1.7725),
        (-46.017, 0.9, 1.80518),  # 25
        (-55.834, d26, None),  # 26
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
out["fg1"] = focal_length(build(table[0:4], first=1))
out["fg2"] = focal_length(build(table[4:10], first=5))
out["fg3"] = focal_length(build(table[10:26], first=11))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
