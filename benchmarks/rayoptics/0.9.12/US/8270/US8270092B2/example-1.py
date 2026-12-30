"""Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.71 to 2.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d10, d19, d23
    1: (1.04, 1.196, 0.102, 0.025, -0.002382182),
    2: (0.538, 0.624, 0.709, 0.483, -0.001936403),
    3: (0.421, 0.345, 0.921, 0.666, -0.001259609),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-81.0, 0.18043, -0.12492, 0.08935, -0.024146),
    2: (0.0, 0.15578, -0.16356, 0.13512, -0.05691),
}  # fmt: skip


def rows(d4, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-9.783, 0.215, 1.491),  # 1
        (0.0, 0.438, None),
        (-2.442, 0.077, 1.6584),
        (1.557, d4, None),
        (-24.079, 0.151, 1.8061),  # 5
        (-3.224, 0.005, None),
        (1.835, 0.195, 1.834),
        (8.674, d8, None),
        (1.941, 0.169, 1.4875),
        (-15.221, d10, None),  # 10
        (-2.269, 0.051, 1.8052),
        (1.758, 0.065, None),
        (-9.479, 0.146, 1.6385),
        (-1.284, 0.06, None),
        (-0.816, 0.077, 1.8052),  # 15
        (2.738, 0.337, 1.6516),
        (-1.23, 0.046, None),
        (10.442, 0.269, 1.8052),
        (-1.998, d19, None),
        (3.357, 0.243, 1.6031),  # 20
        (-4.731, 0.623, None),
        (0.0, 1.343, 1.5163),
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
