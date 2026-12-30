"""Projection zoom lens, 11 elements, 1 to 1.8 mm, f/1.71 to 2.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d10, d19, d23
    1: (1.717, 1.884, 0.147, 0.028, -0.0009794785),
    2: (0.837, 1.482, 0.809, 0.642, -0.001317005),
    3: (0.569, 1.015, 1.15, 1.032, -0.0009322881),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-78.5909, 0.089799, -0.032867, 0.0099245, -0.0011292),
    2: (-81.0, 0.10212, -0.054693, 0.016013, -0.0029719),
}  # fmt: skip


def rows(d4, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-55.016, 0.246, 1.491),  # 1
        (6.733, 0.669, None),
        (-3.41, 0.088, 1.6385),
        (1.752, d4, None),
        (-40.517, 0.262, 1.834),  # 5
        (-4.884, 0.006, None),
        (2.525, 0.24, 1.7995),
        (10.936, d8, None),
        (2.141, 0.231, 1.5638),
        (-13.559, d10, None),  # 10
        (-3.458, 0.059, 1.8052),
        (1.914, 0.066, None),
        (131.663, 0.155, 1.744),
        (-1.96, 0.074, None),
        (-1.041, 0.088, 1.8052),  # 15
        (3.137, 0.441, 1.6031),
        (-1.522, 0.058, None),
        (9.374, 0.306, 1.8052),
        (-2.645, d19, None),
        (4.899, 0.296, 1.5638),  # 20
        (-3.965, 0.714, None),
        (0.0, 1.539, 1.5163),
        (0.0, d23, None),  # 23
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
