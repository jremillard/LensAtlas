"""Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.61 to 1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d10, d19, d23
    1: (1.263, 1.764, 0.208, 0.026, 0.01107153),
    2: (0.644, 1.196, 0.876, 0.54, 0.01066124),
    3: (0.511, 0.889, 1.084, 0.771, 0.01104682),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    1: (-34.4435, 0.08696, 0.026037, -0.053858, -0.0027447, 0.020862, -0.0027054, -0.0012015),
    2: (-74.279, 0.091219, 0.04867, -0.093562, -0.018541, 0.054274, -0.0063744, -0.0065984),
}  # fmt: skip


def rows(d4, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-4.189, 0.239, 1.491),  # 1
        (-7.999, 0.624, None),
        (-3.033, 0.075, 1.7725),
        (2.02, d4, None),
        (-12.714, 0.217, 1.834),  # 5
        (-3.517, 0.005, None),
        (2.497, 0.246, 1.7995),
        (14.047, d8, None),
        (2.63, 0.235, 1.6385),
        (-9.892, d10, None),  # 10
        (-2.645, 0.052, 1.8052),
        (2.055, 0.07, None),
        (-18.759, 0.149, 1.7995),
        (-1.737, 0.082, None),
        (-0.931, 0.079, 1.8052),  # 15
        (4.073, 0.357, 1.6204),
        (-1.434, 0.01, None),
        (18.073, 0.336, 1.7552),
        (-1.877, d19, None),
        (3.898, 0.308, 1.6031),  # 20
        (-5.161, 0.835, None),
        (0.0, 1.241, 1.5163),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
