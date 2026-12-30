"""Zoom lens, 11 elements, 1 to 10 mm, f/1.84 to 2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20
    1: (0.17, 2.42, 1.49, 0.7880627),
    2: (1.98, 0.61, 0.56, 1.715503),
    3: (2.49, 0.1, 1.49, 0.7669619),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.548, 0.01291, -0.001786, 0.009025, -0.003035),
    12: (-8.772, -0.001331, 0.007683, 0.0, 0.0),
    16: (-0.07274, -0.00973, 0.004884, -0.0007093, -0.007646),
}  # fmt: skip


def rows(d5, d10, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (12.441, 0.17, 1.92307),  # 1
        (4.13, 1.09, 1.806098),
        (-19.686, 0.04, None),
        (2.971, 0.55, 1.785896),
        (6.043, d5, None),  # 5
        (5.183, 0.12, 1.882997),
        (0.938, 0.49, None),
        (-1.163, 0.12, 1.666718),
        (1.499, 0.42, 1.846659),
        (-11.019, d10, None),  # 10
        (1.418, 0.61, 1.583126),
        (-4.314, 0.17, None),
        (0.0, 0.19, None),
        (1.64, 0.12, 1.922862),
        (1.107, d15, None),  # 15
        (1.971, 0.54, 1.583126),
        (-1.734, 0.12, 1.846659),
        (-3.505, 0.18, None),
        (0.0, 0.8, 1.51633),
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
