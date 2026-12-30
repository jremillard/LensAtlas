"""Zoom lens, 13 elements, 6.6 to 38.1 mm, f/2.93 to 3.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d10, d14, d20, d26
    1: (0.5, 14.831, 4.732, 0.4, 3.300406),
    2: (8.755, 6.576, 2.453, 2.679, 3.309472),
    3: (14.831, 0.5, 0.2, 4.932, 3.287775),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.6307e-05, 2.4482e-06, -3.0163e-08, 0.0),
    7: (0.0, -9.2198e-06, 2.472e-06, 2.245e-07, 0.0),
    14: (0.0, 3.0309e-05, 2.78e-06, -2.9431e-07, 1.1555e-08),
    17: (0.0, -0.00047983, 3.4008e-06, -1.5789e-07, 0.0),
    18: (0.0, 0.00049212, 1.6988e-05, 5.0803e-07, 0.0),
}  # fmt: skip


def rows(d5, d10, d14, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (39.361, 0.8, 1.8335),  # 1
        (25.444, 3.932, 1.48749),
        (-92.731, 0.1, None),
        (18.735, 1.976, 1.65364),
        (35.205, d5, None),  # 5
        (49.39, 0.75, 1.7725),
        (7.17, 4.459, None),
        (-9.753, 0.7, 1.48749),
        (12.601, 1.268, 1.8335),
        (57.77, d10, None),  # 10
        (0.0, 0.5, None),
        (15.739, 1.546, 1.7545),
        (-113.832, 1.0, 1.84666),
        (41.438, d14, None),
        (6.813, 3.315, 1.63237),  # 15
        (-34.984, 1.181, None),
        (-49.645, 1.0, 1.84666),
        (9.148, 1.869, None),
        (11.635, 2.378, 1.54012),
        (-15.552, d20, None),  # 20
        (71.678, 0.8, 1.7545),
        (6.056, 0.121, None),
        (6.248, 2.244, 1.57058),
        (33.647, 1.0, None),
        (0.0, 3.4, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
