"""Microscope built into a smartphone, 2x, embodiment 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.055  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-4.76, 1.92, -4.78, 8.64, -5.63, -3.37, 3.69, 0.0),
    4: (-20.0, 2.78, -6.49, 5.8, -1.92, 0.0, 0.0, 0.0),
    5: (-1.0, -1.88, 7.26, -9.36, 3.99, 0.782, 0.0, 0.0),
    6: (-1.99, 0.107, 1.69, 2.18, -0.197, -6.97, 0.0, 0.0),
    7: (3.1, 1.67, -5.58, 20.0, -31.2, 0.0, 0.0, 0.0),
    8: (-1.0, 1.55, -2.85, 51.3, -240.0, 16.2, 5900.0, -24100.0),
    9: (-4.45, 0.127, -19.1, 91.5, -351.0, 0.0, 0.0, 0.0),
    10: (-20.0, 2.29, -23.3, 120.0, -177.0, 0.0, 0.0, 0.0),
    11: (-1.0, 0.628, -12.7, 94.3, -525.0, 0.0, 0.0, 0.0),
    12: (0.034, -0.161, -2.37, 18.5, 263.0, -26.1, 0.0, 0.0),
    14: (-2.35, -0.0186, -0.0814, -0.0746, -0.11, -0.0627, -0.11, -0.251),
    15: (1.0, -0.125, -0.154, -0.0252, -0.0149, -0.254, -0.342, 1.58),
    16: (0.479, -0.0981, -0.111, -0.0356, 0.0238, 0.222, 0.209, -0.167),
    17: (1.0, 0.0393, -0.0443, 0.00125, 0.0161, 0.0064, 0.0299, -0.0146),
    18: (-9.88, -0.0992, 0.162, -0.0881, 0.023, -0.0184, 0.00652, 0.00343),
    19: (-1.09, -0.0386, 0.0329, -0.00299, 0.0107, -0.000928, -0.000782, 0.0),
    20: (-7.55, -0.0367, 0.011, -0.00238, 0.000284, 1.02e-05, -5.54e-06, 0.0),
    21: (-5.54, -0.0263, 0.0038, -0.000851, 6.95e-05, 3.6e-07, -1.55e-07, 0.0),
    22: (-4.1, -0.0158, -0.000724, 4.03e-05, 3.68e-06, 1.29e-06, 0.0, 0.0),
    23: (-4.1, -0.021, -0.000157, 4.25e-05, 8.96e-06, 2.59e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.075, 1.52),  # 1
    (0.0, 0.25, None),
    (-0.37453, 0.138, 1.54),
    (-0.80645, 0.111, None),
    (-25.0, 0.138, 1.54),  # 5
    (-1.5649, 0.225, None),
    (1.1521, 0.335, 1.54),
    (3.3557, 0.227, None),
    (-0.67114, 0.108, 1.63),
    (-1.8416, 0.058, None),  # 10
    (-12.5, 0.161, 1.54),
    (-0.59524, 0.024, None),
    (0.0, 0.241, None),
    (2.079, 0.403, 1.54),
    (-30.488, 0.419, None),  # 15
    (-3.6765, 0.3, 1.63),
    (-22.321, 0.383, None),
    (-1.5625, 0.583, 1.53),
    (-1.3106, 0.05, None),
    (1.4577, 0.373, 1.53),  # 20
    (0.96154, 0.239, None),
    (0.95238, 0.46, 1.53),
    (1.1779, 1.0, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.528, None),  # 25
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
