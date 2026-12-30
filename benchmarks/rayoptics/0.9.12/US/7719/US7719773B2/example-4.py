"""Zoom lens, 13 elements, 5.2 to 35 mm, f/3.57 to 5.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.26  # no value depends on it

POSITIONS = {  # d9, d14, d15, d22, d24, d26, d32
    1: (0.889, 8.566, 11.188, 5.424, 1.0, 3.167, 0.564941),
    2: (8.828, 0.628, 0.5, 16.113, 3.485, 0.682, 0.553632),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -2.71728e-06, -3.589e-07, 1.70392e-09, 4.11931e-13),
    11: (0.0, -0.000124369, 1.1704e-06, -9.36061e-08, -1.94537e-09),
    16: (0.0, -5.03986e-05, 1.88819e-07, -4.04258e-09, 4.05202e-11),
    22: (0.0, 0.000235721, 1.56156e-06, -1.45635e-07, 2.75915e-09),
    24: (0.0, 0.000377794, 1.16807e-05, 6.58942e-07, -4.4728e-08),
    25: (0.0, 0.000170399, 2.68367e-05, 1.09834e-08, -3.07464e-08),
    27: (0.0, 0.00035946, -5.08998e-05, 1.62131e-06, 0.0),
}  # fmt: skip


def rows(d9, d14, d15, d22, d24, d26, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (28.31032, 0.7, 1.92286),  # 1
        (11.25635, 4.3, None),
        (0.0, 8.0, 1.883),
        (0.0, 8.0, 1.883),
        (0.0, 0.1, None),  # 5
        (85.85108, 2.71603, 1.51633),
        (-17.03452, 0.1, None),
        (16.20458, 2.25308, 1.64),
        (910.38236, d9, None),
        (-31.86938, 0.8, 2.0033),  # 10
        (9.20213, 2.94713, None),
        (-7.46158, 1.06977, 1.58913),
        (35.36813, 1.23606, 1.92286),
        (-16.73301, d14, None),
        (0.0, d15, None),  # 15
        (10.71389, 2.84516, 1.717),
        (-3109.41267, 4.32612, None),
        (11.54987, 3.02339, 1.618),
        (-8.68996, 0.8, 1.90366),
        (8.58883, 0.44713, None),  # 20
        (8.82218, 2.40401, 1.48749),
        (-19.30681, d22, None),
        (-104.23069, 0.8, 1.92286),
        (16.11154, d24, None),
        (21.61061, 3.0, 1.48749),  # 25
        (-10.11978, d26, None),
        (-10.32054, 0.8, 1.7725),
        (-12.64506, 0.1, None),
        (0.0, 0.3, 1.523),
        (0.0, 0.1, None),  # 30
        (0.0, 0.5, 1.5),
        (0.0, d32, None),  # 32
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
print(json.dumps(out))
