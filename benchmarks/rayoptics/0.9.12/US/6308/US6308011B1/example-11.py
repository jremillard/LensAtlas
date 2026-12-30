"""Zoom lens, 7 elements, 1 to 2.51 mm, f/2.53 to 3.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d13, d17
    1: (3.07, 0.93, 0.4917859),
    2: (0.96, 2.35, 0.594476),
    3: (0.53, 3.1, 0.6531906),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.0430972, 0.00565407, -0.0313224, 0.0183623, -0.00659455),
    13: (0.0, 0.0322721, 0.0183486, -0.0344518, -0.0457574, -0.00109165),
    14: (0.0, -0.00609119, -0.00289751, 0.00816177, -0.00523722, 0.0),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (4.9822, 0.274, 1.6779),  # 1
        (1.4332, 0.4235, None),
        (5.5404, 0.1495, 1.7725),
        (1.4714, 0.3338, None),
        (1.9929, 0.4484, 1.84666),  # 5
        (4.9822, d6, None),
        (0.0, 0.0996, None),
        (1.2359, 0.4235, 1.834),
        (8.2906, 0.0583, None),
        (-4.7936, 0.3986, 1.80518),  # 10
        (1.1086, 0.0511, None),
        (1.6379, 0.3737, 1.6935),
        (-2.903, d13, None),
        (3.1077, 0.3737, 1.58313),
        (-24.911, 0.2491, None),  # 15
        (0.0, 0.8719, 1.51633),
        (0.0, d17, None),  # 17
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
