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
    1: (0.3756, 13.8926, 15.00993),
    2: (9.7145, 9.1316, 15.00988),
    3: (15.4956, 0.2897, 15.00995),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 5.7262e-06, -6.315e-09),
    7: (0.0, -4.3571e-05, -5.3616e-08),
    14: (0.0, 8.2942e-05, 1.2728e-07),
}  # fmt: skip


def rows(d4, d10, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (34.537, 7.0, 1.6516),  # 1
        (-35.083, 1.1, 1.80518),
        (-78.118, 0.2, 1.55),
        (-78.118, d4, None),
        (86.978, 0.95, 1.58913),  # 5
        (11.027, 0.2, 1.55),
        (11.027, 3.71, None),
        (-15.006, 0.95, 1.60311),
        (22.17, 2.55, 1.80518),
        (-639.084, d10, None),  # 10
        (15.316, 6.4, 1.6779),
        (0.0, 0.7, 1.7552),
        (35.412, 0.2, 1.55),
        (35.412, 2.1, None),
        (0.0, 1.0, None),  # 15
        (22.245, 2.06, 1.7725),
        (272.449, 0.2, None),
        (12.239, 2.45, 1.7725),
        (44.295, 0.58, None),
        (56.207, 1.0, 1.80518),  # 20
        (7.896, 3.75, None),
        (-9.611, 2.13, 1.7725),
        (-11.774, 0.2, None),
        (20.943, 2.13, 1.7725),
        (-30.546, 0.9, 1.80518),  # 25
        (-37.331, d26, None),  # 26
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
