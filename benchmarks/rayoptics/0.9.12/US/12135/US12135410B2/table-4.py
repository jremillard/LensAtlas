"""Wide-angle lens, 6 elements, 2.1 mm, f/2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-27.8821, 0.072399, -0.027497, 0.0077603, -0.0005551, -0.00053637, 0.00022608, -4.2051e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-89.3044, 0.30876, -0.45351, 1.2085, -3.0039, 5.3834, -6.342, 4.485, -1.4338, -0.37952, 0.61047, -0.2887, 0.072822, -0.0098488, 0.00056335),
    3: (-99.0, 0.77969, -4.3933, 31.525, -192.86, 897.21, -3059.3, 7606.5, -13803.0, 18211.0, -17242.0, 11396.0, -4987.0, 1297.2, -151.75),
    4: (69.1101, 0.64702, -11.025, 205.92, -2685.6, 24111.0, -151580.0, 679950.0, -2200700.0, 5146500.0, -8608700.0, 10036000.0, -7741000.0, 0.0, 0.0),
    6: (90.8832, -0.010444, -1.5237, 52.49, -1069.5, 13610.0, -115750.0, 682390.0, -2836100.0, 8316700.0, -16953000.0, 23181000.0, -19832000.0, 9201600.0, -1598600.0),
    7: (0.842, 0.055284, -6.0958, 113.24, -1263.2, 9418.8, -48977.0, 181850.0, -487890.0, 946980.0, -1315800.0, 1274700.0, -817070.0, 311150.0, -53259.0),
    8: (-98.2894, -0.15836, -0.37566, 2.0858, 4.6965, -90.19, 476.13, -1492.5, 3136.2, -4583.1, 4680.5, -3279.4, 1502.3, -405.2, 48.758),
    9: (-3.8547, -0.052552, -0.72235, 4.4097, -15.811, 40.449, -75.715, 103.26, -101.18, 69.314, -31.344, 8.0819, -0.53927, -0.25877, 0.051385),
    10: (-36.7197, 0.050095, -0.34848, 1.2419, -2.8868, 4.8938, -6.0235, 5.3667, -3.4738, 1.6347, -0.55408, 0.1318, -0.020848, 0.0019612, -8.2399e-05),
    11: (-1.273, 0.42442, -1.5577, 4.1022, -7.5228, 9.761, -9.0686, 6.0695, -2.9051, 0.96849, -0.21162, 0.025845, -0.00064094, -0.0002301, 2.0873e-05),
    12: (-0.6082, -0.024938, -1.0471, 2.9949, -5.0069, 5.6808, -4.5927, 2.7069, -1.1739, 0.37394, -0.086338, 0.014039, -0.0015223, 9.8691e-05, -2.89e-06),
    13: (-0.9896, -0.70886, 0.75972, -0.66415, 0.43767, -0.21477, 0.078743, -0.021667, 0.0044763, -0.00068989, 7.807e-05, -6.293e-06, 3.4178e-07, -1.1203e-08, 1.673e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.1742, 0.7859, 1.55),  # 1
    (-3.4439, 0.2066, None),
    (-29.0, 0.22, 1.55),
    (7.1141, 0.3627, None),
    (0.0, 0.0514, None),  # 5
    (9.6327, 0.7358, 1.55),
    (-1.4696, 0.1, None),
    (5.0277, 0.2, 1.68),
    (2.9304, 0.3808, None),
    (-3.6375, 1.1004, 1.55),  # 10
    (-0.884, 0.1, None),
    (2.2421, 0.5, 1.67),
    (0.7903, 0.601, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3919, None),  # 15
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
