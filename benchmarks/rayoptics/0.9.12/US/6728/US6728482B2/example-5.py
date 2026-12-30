"""Zoom lens, 10 elements, 4.5 to 12.9 mm, f/2 to 3.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d8, d13, d15, d19
    1: (1.5, 12.201, 0.9, 2.658, 0.7505915),
    2: (4.764, 3.853, 1.2, 7.442, 0.7516373),
    3: (1.5, 1.149, 1.501, 13.108, 0.7537651),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -0.00013188674, -0.00011077449, 3.6905376e-06, -2.9138999e-07),
    8: (0.0, -7.2069648e-05, 4.5751204e-05, 7.2652405e-07, 0.0),
    15: (0.0, 0.0015958174, -1.1349576e-05, 1.9068718e-05, -9.4307372e-07),
    16: (0.0, -0.00020231807, 9.2943008e-05, -3.9179305e-06, 1.5776897e-07),
    17: (0.0, 0.0011215385, 2.9269875e-05, 1.2347517e-05, 0.0),
}  # fmt: skip


def rows(d4, d8, d13, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (29.225, 0.8, 1.58913),  # 1
        (9.824, 2.288, None),
        (0.0, 8.0, 1.84666),
        (0.0, d4, None),
        (37.705, 0.8, 1.48749),  # 5
        (4.423, 0.5, None),
        (5.513, 2.0, 1.85),
        (8.515, d8, None),
        (0.0, 0.65, None),
        (6.604, 4.885, 1.7545),  # 10
        (-7.48, 0.01, 1.514),
        (-7.48, 0.8, 1.7985),
        (-19.278, d13, None),
        (-7.554, 0.8, 1.5834),
        (153.332, d15, None),  # 15
        (7.127, 4.046, 1.5251),
        (-66.811, 1.0, None),
        (0.0, 1.5, 1.5168),
        (0.0, d19, None),  # 19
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
