"""Zoom lens, 11 elements, 4.45 to 12.7 mm, f/2.7 to 2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d8, d17, d21, d23
    1: (1.5, 10.824, 1.112, 2.53, 1.198689),
    2: (3.907, 3.774, 7.313, 0.971, 1.19825),
    3: (1.412, 1.0, 12.854, 0.7, 1.196582),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00028635, 1.5667e-05, -5.7168e-07),
    4: (0.0, -0.00017053, 8.0129e-06, -9.4476e-07),
    17: (0.0, 0.0014359, 1.9756e-05, 2.432e-06),
    18: (0.0, -0.0014772, -2.823e-05, 3.9925e-06),
    19: (0.0, -0.0012532, -1.5384e-05, 2.8984e-06),
}  # fmt: skip


def rows(d4, d8, d17, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (11.274, 1.0, 1.7433),  # 1
        (5.143, 3.5, None),
        (302.871, 1.8, 1.522),
        (-39.78, d4, None),
        (-20.0, 0.8, 1.63854),  # 5
        (10.669, 0.8, None),
        (12.45, 1.55, 1.84666),
        (48.662, d8, None),
        (0.0, 0.6, None),
        (11.059, 1.807, 1.7725),  # 10
        (137.002, 0.1, None),
        (7.339, 2.8, 1.7545),
        (-37.431, 0.01, 1.514),
        (-37.431, 0.712, 1.84666),
        (6.744, 1.282, None),  # 15
        (9.773, 1.5, 1.522),
        (33.228, d17, None),
        (22.508, 1.0, 1.5834),
        (8.706, 0.773, None),
        (53.706, 1.801, 1.7859),  # 20
        (-10.576, d21, None),
        (0.0, 2.0, 1.5168),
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
