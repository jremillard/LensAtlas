"""Zoom lens, 8 elements, 39.8 to 117.769 mm, f/5.572 to 14.526. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (9.2956, 8.412),
    2: (3.5626, 35.166),
    3: (0.95, 71.243),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    10: (0.0, 0.00030023, 1.4291e-06, -6.6594e-09, 3.6308e-09),
    11: (0.0, 0.0007862, -1.6924e-05, 2.3909e-07, -9.2992e-10),
    13: (-38.1604, -0.00079297, 7.3176e-06, 1.1123e-07, -2.4001e-09),
    14: (0.0, -0.00039545, -1.0773e-07, 9.5077e-08, -8.8503e-10),
    15: (0.0, -4.5758e-05, -1.424e-07, -2.7511e-09, 4.398e-10),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-11.1787, 0.6, 1.70626),  # 1
        (-24.6144, 0.2, None),
        (11.5646, 2.7, 1.497),
        (-11.1426, 0.2361, None),
        (-9.9083, 0.77, 1.603),  # 5
        (-12.7012, 0.4047, None),
        (0.0, 0.6, None),
        (90.7359, 0.777, 1.741),
        (18.3699, 2.7717, 1.53996),
        (-1652.9569, d10, None),  # 10
        (-18.3019, 1.3211, 1.7859),
        (-68.6109, 0.6422, None),
        (36.4765, 3.6, 1.84666),
        (-151.7592, 4.296, None),
        (-9.0364, 2.0897, 1.7725),  # 15
        (-21.4648, d16, None),  # 16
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
