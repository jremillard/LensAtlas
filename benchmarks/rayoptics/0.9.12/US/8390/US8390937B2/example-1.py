"""Zoom lens, 9 elements, 6.489 to 30.583 mm, f/3.01 to 5.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.32  # no value depends on it

POSITIONS = {  # d3, d9, d16, d18, d20
    1: (1.38393, 15.77947, 4.55368, 4.31104, 1.069671),
    2: (7.18641, 7.31912, 7.45583, 5.69762, 1.05678),
    3: (10.16713, 2.35477, 18.92418, 4.3165, 1.031579),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.8796, 0.00047998, 1.712e-05, -2.9455e-07, 1.7916e-08),
    11: (-1.9399, -1.2447e-07, 1.1148e-05, -1.7135e-06, 8.2559e-08),
    17: (-1.8261, -7.7954e-05, 5.3131e-06, -2.8052e-07, 4.6362e-09),
}  # fmt: skip


def rows(d3, d9, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (17.5627, 0.9, 1.92286),  # 1
        (14.1701, 3.9, 1.64),
        (127.4165, d3, None),
        (47.1921, 1.0, 1.8061),
        (6.0091, 2.7, None),  # 5
        (-23.5464, 0.8, 1.754998),
        (15.3863, 0.2, None),
        (11.089, 2.0, 1.808095),
        (478.8128, d9, None),
        (0.0, 1.15, None),  # 10
        (8.474, 2.3, 1.58913),
        (-20.3873, 0.2, None),
        (9.4093, 2.0, 1.804),
        (-38.229, 0.8, 1.72825),
        (5.0271, 1.0, None),  # 15
        (0.0, d16, None),
        (15.5789, 1.7, 1.51473),
        (-81.1912, d18, None),
        (0.0, 1.053, 1.51633),
        (0.0, d20, None),  # 20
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
