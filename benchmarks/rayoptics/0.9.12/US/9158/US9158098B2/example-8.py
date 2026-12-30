"""Zoom lens, 14 elements, 4.55 to 174.87 mm, f/3.88 to 6.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.23  # no value depends on it

POSITIONS = {  # d8, d14, d20, d24, d28
    1: (0.45, 17.04, 1.62, 2.94, 7.65),
    2: (20.15, 6.31, 15.0, 3.71, 3.64),
    3: (29.59, 0.5, 10.46, 25.88, 1.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 0.000476328, -4.27053e-06, -2.38538e-08, 1.2232e-09),
    10: (0.0, 0.000312905, 8.26113e-06, -5.12817e-07, 4.04e-08),
    16: (0.0, -0.00033161, -1.54498e-06, -1.23895e-07, 3.08278e-09),
    17: (0.0, 0.000255408, -2.20119e-06, 6.28543e-08, 2.2943e-09),
    20: (0.0, -0.000117194, -2.80936e-06, -1.04559e-07, -1.75334e-08),
    24: (0.0, -3.05045e-05, 6.39706e-06, -4.80035e-07, 2.54192e-08),
    25: (0.0, -0.000173738, 2.4105e-05, -8.73902e-07, 2.56806e-08),
    26: (0.0, 0.000113879, 2.90597e-05, -1.20098e-06, 2.77084e-08),
}  # fmt: skip


def rows(d8, d14, d20, d24, d28):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (76.797, 1.0, 1.91082),  # 1
        (36.937, 0.14, None),
        (38.956, 2.99, 1.497),
        (-2000.0, 0.1, None),
        (34.3, 3.03, 1.43875),  # 5
        (330.561, 0.1, None),
        (29.129, 2.95, 1.43875),
        (127.943, d8, None),
        (-29.431, 0.4, 1.864),
        (7.934, 2.13, None),  # 10
        (-9.728, 0.45, 1.72916),
        (18.262, 0.54, None),
        (21.117, 1.44, 1.94595),
        (-38.768, d14, None),
        (0.0, 0.5, None),  # 15
        (6.776, 2.61, 1.58313),
        (-26.062, 0.9, None),
        (31.424, 0.8, 1.91082),
        (5.051, 2.86, 1.48749),
        (-14.05, d20, None),  # 20
        (0.0, 0.4, 1.497),
        (8.768, 0.11, None),
        (9.3, 0.44, 1.51633),
        (13.721, d24, None),
        (21.004, 1.76, 1.4971),  # 25
        (-11.279, 0.12, None),
        (-21.3, 0.36, 1.8044),
        (-34.36, d28, None),
        (0.0, 1.0, 1.51633),
        (0.0, 0.4, None),  # 30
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
