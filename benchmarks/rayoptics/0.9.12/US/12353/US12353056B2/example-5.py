"""Camera lens, 7 elements, 4.59 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-1.89, 0.02174, 0.05186, -0.2024, 0.2661, 0.6342, -3.462, 7.29, -9.243, 7.75, -4.408, 1.686, -0.4161, 0.05988, -0.003818),
    2: (-38.268, -0.01955, 0.09062, -0.5474, 1.903, -4.313, 6.794, -7.841, 6.918, -4.793, 2.597, -1.056, 0.2978, -0.05108, 0.003968),
    3: (15.522, -0.06417, 0.309, -2.63, 15.96, -63.53, 173.0, -332.2, 457.3, -453.3, 321.1, -158.8, 52.08, -10.19, 0.9018),
    4: (13.882, -0.01825, -0.112, 0.6281, 2.822, -47.13, 263.9, -871.1, 1900.0, -2847.0, 2955.0, -2089.0, 961.1, -259.4, 31.16),
    5: (9.426, -0.008576, -0.07135, 1.919, -21.57, 139.8, -587.2, 1690.0, -3427.0, 4949.0, -5065.0, 3590.0, -1675.0, 462.7, -57.32),
    6: (-35.186, -0.01644, -0.1209, 1.689, -12.39, 56.69, -176.7, 392.1, -633.3, 748.6, -642.1, 389.2, -158.0, 38.54, -4.263),
    7: (43.011, -0.1177, 0.0511, -1.487, 17.44, -98.95, 353.2, -857.5, 1464.0, -1780.0, 1535.0, -919.0, 363.2, -85.3, 9.018),
    8: (99.0, -0.1516, 0.4187, -2.222, 9.632, -30.99, 71.92, -120.7, 147.1, -130.0, 82.33, -36.38, 10.64, -1.852, 0.145),
    9: (-31.843, -0.241, 0.6818, -3.292, 12.39, -31.98, 57.46, -73.72, 68.47, -46.12, 22.28, -7.508, 1.674, -0.2214, 0.01313),
    10: (0.72, -0.2499, 0.2033, -0.4528, 1.453, -3.385, 5.319, -5.833, 4.576, -2.586, 1.042, -0.2909, 0.05332, -0.005754, 0.0002765),
    11: (5.354, -0.001833, -0.06412, 0.1306, -0.1865, 0.2058, -0.1887, 0.131, -0.06457, 0.02211, -0.005194, 0.0008201, -8.314e-05, 4.889e-06, -1.269e-07),
    12: (-6.472, 0.03875, 0.02928, -0.1125, 0.2311, -0.2804, 0.2097, -0.1037, 0.03536, -0.008486, 0.001434, -0.0001671, 1.281e-05, -5.809e-07, 1.181e-08),
    13: (-1.196, -0.2006, 0.08849, -0.01217, -0.006228, 0.004165, -0.001254, 0.0002398, -3.169e-05, 2.973e-06, -1.984e-07, 9.238e-09, -2.856e-10, 5.279e-12, -4.418e-14),
    14: (-5.061, -0.1217, 0.07183, -0.0307, 0.009758, -0.002339, 0.0004252, -5.899e-05, 6.276e-06, -5.089e-07, 3.085e-08, -1.348e-09, 3.991e-11, -7.126e-13, 5.772e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9413, 0.6799, 1.544),  # 1
    (5.4697, 0.107, None),
    (8.7156, 0.22, 1.671),
    (5.063, 0.1698, None),
    (10.6084, 0.3491, 1.535),  # 5
    (-32.4781, 0.2922, None),
    (-11.766, 0.22, 1.671),
    (315.1824, 0.2787, None),
    (4.75, 0.22, 1.614),
    (4.7, 0.371, None),  # 10
    (6.2257, 0.4026, 1.567),
    (-5.1805, 0.7631, None),
    (15.9887, 0.5117, 1.535),
    (1.6921, 0.2, None),
    (0.0, 0.11, 1.517),  # 15
    (0.0, 0.605, None),  # 16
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
