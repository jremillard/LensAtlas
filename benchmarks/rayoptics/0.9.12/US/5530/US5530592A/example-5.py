"""Zoom lens, 11 elements, 1 to 10 mm, f/1.65 to 1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d15, d24
    1: (0.19, 5.35, 2.25, 0.25847),
    2: (3.24, 2.3, 1.75, 0.757066),
    3: (5.27, 0.27, 2.25, 0.266902),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-4352.0, -0.00504, 0.00188, -0.001175, -0.0002798),
    21: (-5.51, 0.003988, 0.0005564, 0.0006141, -0.0002209),
}  # fmt: skip


def rows(d5, d11, d15, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (9.706, 0.321, 1.80518),  # 1
        (5.409, 1.16, 1.51633),
        (1713.793, 0.035, None),
        (6.342, 0.625, 1.6968),
        (31.759, d5, None),  # 5
        (4.624, 0.142, 1.883),
        (1.649, 0.722, None),
        (-2.569, 0.142, 1.6968),
        (2.896, 0.178, None),
        (3.254, 0.392, 1.84666),  # 10
        (-34.333, d11, None),
        (0.0, 0.267, None),
        (121.593, 0.714, 1.61293),
        (-1.968, 0.142, 1.7725),
        (-6.912, d15, None),  # 15
        (3.821, 0.642, 1.51633),
        (-5.79, 0.026, None),
        (5.124, 0.178, 1.84666),
        (2.187, 0.535, None),
        (2.335, 0.821, 1.48749),  # 20
        (-4.801, 0.714, None),
        (0.0, 0.446, 1.51633),
        (0.0, 3.571, 1.60342),
        (0.0, d24, None),  # 24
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
