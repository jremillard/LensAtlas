"""Microscope built into a smartphone, 3x, embodiment 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-5.52, 5.0, -24.3, 90.1, -176.0, 55.1, 463.0, -625.0),
    4: (-14.1, 9.36, -44.8, 59.4, 115.0, -432.0, 428.0, -124.0),
    5: (-3.74, 9.57, -104.0, 228.0, -622.0, 12000.0, -50800.0, 58700.0),
    6: (-6.57, 20.6, -309.0, 283.0, 17200.0, 65700.0, -2350000.0, 10600000.0),
    7: (-29.4, 23.2, -420.0, 4840.0, -39400.0, 198000.0, 608000.0, -11600000.0),
    8: (12.8, 4.76, 7.04, -963.0, 27400.0, -210000.0, 626000.0, -17100000.0),
    9: (-1.95, -0.918, -10.4, -983.0, 29700.0, -341000.0, -1180000.0, 18800000.0),
    10: (0.0, 1.12, 18.2, -364.0, 9620.0, 135000.0, -4800000.0, 19800000.0),
    11: (0.0, 0.339, 41.6, -351.0, 12700.0, -18900.0, 174000.0, -9540000.0),
    12: (-0.337, -0.393, -9.26, 353.0, -5950.0, 118000.0, -445000.0, 7080000.0),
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
    (0.0, 0.075, 1.517),  # 1
    (0.0, 0.125, None),
    (-0.37037, 0.211, 1.54),
    (-0.41667, 0.013, None),
    (0.36101, 0.124, 1.64),  # 5
    (0.22727, 0.0635, None),
    (0.4878, 0.145, 1.54),
    (1.9802, 0.102, None),
    (-0.68027, 0.0575, 1.64),
    (-1.9194, 0.0193, None),  # 10
    (-41.494, 0.161, 1.54),
    (-0.42194, 0.123, None),
    (0.0, 0.5, None),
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
    (0.0, 0.497, None),  # 25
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
