"""Miniature camera lens, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    2: (0.0, -0.0056016, 0.025386, -0.079933, 0.15298, -0.15513, 0.0065265, 0.21173, -0.31809, 0.25617, -0.1305, 0.043216, -0.0090371, 0.0010845, -5.6875e-05),
    3: (-0.5798, -0.014029, -0.0015839, -0.01537, 0.10622, -0.3678, 0.79016, -1.1301, 1.1145, -0.76943, 0.37133, -0.12274, 0.026476, -0.0033559, 0.00018949),
    4: (-0.2703, -0.03697, 0.0025724, -0.056727, 0.36048, -1.2299, 2.7431, -4.1678, 4.4195, -3.3045, 1.7351, -0.62575, 0.14751, -0.020449, 0.0012625),
    5: (0.181, -0.01675, -0.069557, 0.54483, -2.7554, 9.3175, -21.572, 35.059, -40.533, 33.425, -19.481, 7.8268, -2.0592, 0.31893, -0.022021),
    6: (0.0, 0.016798, -0.068887, 0.19986, -0.71024, 2.1377, -4.9255, 8.2136, -9.755, 8.1968, -4.815, 1.9261, -0.49777, 0.074548, -0.0048825),
    7: (0.0, 0.040769, -0.31882, 1.5343, -5.4887, 14.034, -25.809, 34.414, -33.44, 23.627, -11.988, 4.2491, -0.99736, 0.13911, -0.0087156),
    8: (0.0, -0.035693, -0.23036, 1.0647, -4.0021, 11.379, -23.472, 34.933, -37.608, 29.242, -16.241, 6.278, -1.6038, 0.24332, -0.016599),
    9: (0.0, -0.044543, -0.046643, 0.015756, 0.16335, -0.42786, 0.58019, -0.50664, 0.30185, -0.12424, 0.034848, -0.0063754, 0.00068719, -3.3138e-05, 0.0),
    10: (-0.2314, 0.067786, -0.15029, 0.23455, -0.27701, 0.22301, -0.11257, 0.0264, 0.0055597, -0.0068823, 0.0026792, -0.00060352, 8.4296e-05, -6.9064e-06, 2.5765e-07),
    11: (0.0, -0.21757, 0.0495, 0.21152, -0.37635, 0.33949, -0.18929, 0.065154, -0.011569, -0.00039892, 0.00076919, -0.00019844, 2.6297e-05, -1.858e-06, 5.555e-08),
    12: (-1.0, -0.14533, 0.048984, -0.036437, 0.033487, -0.022365, 0.0096455, -0.0027648, 0.00054633, -7.592e-05, 7.43e-06, -5.0252e-07, 2.2391e-08, -5.9199e-10, 7.039e-12),
    13: (-98.9861, 0.30001, -0.41925, 0.34515, -0.1938, 0.076708, -0.021892, 0.004566, -0.00069936, 7.839e-05, -6.3434e-06, 3.6028e-07, -1.3612e-08, 3.0696e-10, -3.1242e-12),
    14: (0.0, -0.1645, 0.039923, 0.022919, -0.018705, 0.006304, -0.0012999, 0.00018111, -1.7701e-05, 1.2253e-06, -5.9406e-08, 1.949e-09, -4.0282e-11, 4.5103e-13, -1.8247e-15),
    15: (-1.0, -0.18953, 0.090694, -0.034765, 0.012162, -0.0037762, 0.00092149, -0.00016484, 2.1182e-05, -1.9434e-06, 1.2605e-07, -5.6424e-09, 1.658e-10, -2.8779e-12, 2.2359e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6681, None),  # 1
    (2.069, 0.918, 1.5),
    (5.4715, 0.2169, None),
    (5.6741, 0.25, 1.67),
    (5.0128, 0.3358, None),  # 5
    (-20.3759, 0.3534, 1.54),
    (-9.2057, 0.1442, None),
    (10.4182, 0.2583, 1.67),
    (7.1054, 0.5326, None),
    (-7.0922, 0.3885, 1.57),  # 10
    (11.363, 0.0778, None),
    (1.3998, 0.3903, 1.54),
    (4.2919, 0.8264, None),
    (68.9889, 0.3861, 1.54),
    (2.2643, 0.4331, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.4119, None),  # 17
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
