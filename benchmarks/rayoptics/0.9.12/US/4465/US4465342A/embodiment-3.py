"""Zoom lens, 15 elements, 14 to 42 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.7  # no value depends on it

POSITIONS = {  # d4, d10, d25
    1: (1.0615, 14.1372, 10.71162),
    2: (10.4003, 9.3762, 10.71163),
    3: (16.1815, 0.5343, 10.7117),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 7.6578e-06, -7.4899e-09),
    7: (0.0, -4.3082e-05, 2.0589e-07),
    14: (0.0, 0.00010318, 3.5192e-07),
}  # fmt: skip


def rows(d4, d10, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (36.369, 7.7, 1.60311),  # 1
        (-34.454, 1.1, 1.80518),
        (-56.378, 0.2, 1.55),
        (-56.378, d4, None),
        (136.612, 0.95, 1.7725),  # 5
        (13.859, 0.2, 1.55),
        (13.859, 3.0, None),
        (-16.081, 0.95, 1.6779),
        (25.989, 2.0, 1.80518),
        (-87.934, d10, None),  # 10
        (14.184, 6.4, 1.6779),
        (0.0, 0.7, 1.7552),
        (33.558, 0.2, 1.55),
        (33.558, 2.1, None),
        (0.0, 1.0, None),  # 15
        (25.026, 1.36, 1.7725),
        (33.089, 0.2, None),
        (9.493, 2.8, 1.7725),
        (21.496, 2.7, None),
        (50.493, 1.0, 1.84666),  # 20
        (7.127, 1.79, None),
        (28.822, 2.13, 1.7725),
        (-33.548, 0.2, None),
        (9.128, 2.8, 1.7725),
        (12.628, d25, None),  # 25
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
