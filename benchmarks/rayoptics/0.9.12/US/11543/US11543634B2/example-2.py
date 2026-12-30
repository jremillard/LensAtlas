"""Miniature camera lens, 7 elements, 6.23 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0036, -0.0021474, -0.0042765, 0.0087403, -0.013742, 0.01283, -0.0075157, 0.0026634, -0.00052609, 4.4114e-05),
    2: (-5.1147, -0.021614, 0.044036, -0.049799, 0.050119, -0.03894, 0.020643, -0.0069196, 0.001319, -0.00010858),
    3: (-99.0, -0.043271, 0.06744, -0.093394, 0.10828, -0.086601, 0.045344, -0.014967, 0.0028493, -0.00024082),
    4: (0.0036, -0.16485, 0.16213, -0.29035, 0.41668, -0.36689, 0.18964, -0.052819, 0.0060218, 2.8015e-05),
    5: (-0.0135, -0.16533, 0.092239, -0.12856, 0.1767, -0.034628, -0.17597, 0.19738, -0.084859, 0.013385),
    6: (-0.6953, -0.0057568, 0.0068302, -0.060757, 0.55324, -1.2803, 1.7474, -1.5018, 0.74084, -0.15673),
    7: (-0.2473, -0.020405, 0.030747, 0.10057, -0.12983, 0.14415, -0.12799, 0.049483, 0.011901, -0.0096639),
    8: (-0.0248, -0.04031, 0.10154, -0.29172, 1.0693, -2.3154, 3.0647, -2.455, 1.0905, -0.20304),
    9: (98.936, -0.088043, -0.1451, 0.7769, -2.7398, 5.9403, -8.0891, 6.7262, -3.1339, 0.62683),
    10: (11.1303, -0.094998, 0.0010746, 0.055237, -0.25265, 0.5379, -0.6526, 0.46069, -0.17828, 0.029455),
    11: (-86.1959, -0.099763, 0.0033639, -0.04853, 0.011823, 0.016317, -0.0029988, -0.0049611, 0.0023287, -0.00029709),
    12: (-99.0, -0.11715, 0.087008, -0.13078, 0.089851, -0.036624, 0.012382, -0.0034659, 0.00058958, -4.1505e-05),
    13: (2.5082, -0.34296, 0.49516, -0.41826, 0.23014, -0.085843, 0.021906, -0.003685, 0.00036781, -1.6422e-05),
    14: (19.4178, -0.33978, 0.38925, -0.31796, 0.18504, -0.075475, 0.020669, -0.0035872, 0.00035491, -1.5173e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8886, 1.2518, 1.55),  # 1
    (-10.1371, 0.03, None),
    (-92445.2045, 0.24, 1.67),
    (2.5581, 0.0485, None),
    (2.0388, 0.2708, 1.65),  # 5
    (2.5883, 0.2986, None),
    (6.3173, 0.24, 1.55),
    (3.144, 0.5856, None),
    (-11.9397, 0.3735, 1.67),
    (-6.6635, 0.6621, None),  # 10
    (4.5415, 0.24, 1.55),
    (4.3121, 0.4732, None),
    (-5.0499, 0.4349, 1.54),
    (14.2492, 0.3924, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.2985, None),  # 16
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
