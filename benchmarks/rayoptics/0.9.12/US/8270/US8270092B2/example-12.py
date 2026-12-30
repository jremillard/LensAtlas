"""Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.7 to 2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d10, d19, d23
    1: (1.072, 1.158, 0.102, 0.025, -0.0001399766),
    2: (0.556, 0.626, 0.669, 0.499, -0.0003508992),
    3: (0.433, 0.356, 0.871, 0.686, 0.001957251),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-81.0002, 0.18771, -0.1307, 0.091879, -0.023983),
    2: (0.0, 0.16012, -0.16976, 0.13718, -0.056545),
}  # fmt: skip


def rows(d4, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-10.997, 0.215, 1.491),  # 1
        (0.0, 0.427, None),
        (-2.475, 0.077, 1.6584),
        (1.534, d4, None),
        (-31.107, 0.146, 1.8061),  # 5
        (-3.378, 0.005, None),
        (1.824, 0.188, 1.834),
        (9.275, d8, None),
        (1.862, 0.168, 1.4875),
        (-18.007, d10, None),  # 10
        (-2.205, 0.051, 1.8467),
        (1.72, 0.064, None),
        (-6.473, 0.131, 1.8),
        (-1.328, 0.054, None),
        (-0.833, 0.077, 1.8052),  # 15
        (2.356, 0.324, 1.6204),
        (-1.243, 0.071, None),
        (7.37, 0.301, 1.7174),
        (-1.76, d19, None),
        (3.35, 0.242, 1.6031),  # 20
        (-4.885, 0.624, None),
        (0.0, 1.344, 1.5163),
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
