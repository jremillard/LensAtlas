"""Zoom lens, 11 elements, 39.319 to 154.54 mm, f/4.96 to 12.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d20
    1: (3.70124, 12.41552, 8.287),
    2: (12.2128, 5.84453, 31.19222),
    3: (19.0813, 1.6761, 68.64026),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0893, 7.6179e-05, 4.3848e-08, 1.241e-08, -4.9402e-10),
    14: (-6.4971, 3.3365e-05, 7.5545e-09, 1.2787e-10, 1.0155e-11),
}  # fmt: skip


def rows(d4, d13, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-36.4493, 1.2, 1.84666),  # 1
        (-55.5727, 0.2, None),
        (25.3519, 2.4287, 1.497),
        (-133.6935, d4, None),
        (0.0, 1.55, None),  # 5
        (-17.4506, 1.0, 1.7725),
        (8.8387, 3.2826, 1.69895),
        (-82.2223, 0.2, None),
        (28.109, 3.3851, 1.58913),
        (-19.8676, 0.7812, None),  # 10
        (-26.8571, 1.0, 1.80518),
        (26.8571, 3.5757, 1.6968),
        (-14.8017, d13, None),
        (-38.032, 0.25, 1.5254),
        (-47.6271, 1.3, 1.7725),  # 15
        (47.6271, 0.1, None),
        (33.318, 3.5723, 1.80518),
        (-162.7512, 4.5439, None),
        (-14.2928, 1.5, 1.6968),
        (-392.1561, d20, None),  # 20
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
