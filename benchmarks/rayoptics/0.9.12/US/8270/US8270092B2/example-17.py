"""Projection zoom lens, 11 elements, 1 to 1.65 mm, f/1.56 to 2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d10, d19, d23
    1: (1.177, 1.225, 0.121, 0.021, 0.007080721),
    2: (0.512, 0.99, 0.473, 0.579, 0.000786367),
    3: (0.343, 0.802, 0.617, 0.791, 0.0003598033),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    1: (-35.4083, 0.24712, -0.070551, -0.11347, 0.03247, 0.082804, -0.053824, 0.0098125),
    2: (-41.4016, 0.29634, -0.23797, 0.15187, -0.11817, -0.053963, 0.15986, -0.069953),
}  # fmt: skip


def rows(d4, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-4.844, 0.165, 1.491),  # 1
        (-15.965, 0.588, None),
        (-2.611, 0.07, 1.5891),
        (1.639, d4, None),
        (-33.244, 0.2, 1.834),  # 5
        (-3.09, 0.009, None),
        (1.547, 0.205, 1.713),
        (3.808, d8, None),
        (1.542, 0.214, 1.6584),
        (0.0, d10, None),  # 10
        (-2.636, 0.044, 1.8052),
        (1.308, 0.106, None),
        (-3.552, 0.116, 1.7725),
        (-1.338, 0.058, None),
        (-0.799, 0.065, 1.7552),  # 15
        (2.144, 0.327, 1.713),
        (-1.248, 0.156, None),
        (11.477, 0.211, 1.8052),
        (-2.443, d19, None),
        (2.342, 0.343, 1.5163),  # 20
        (-3.613, 0.554, None),
        (0.0, 1.03, 1.5163),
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
