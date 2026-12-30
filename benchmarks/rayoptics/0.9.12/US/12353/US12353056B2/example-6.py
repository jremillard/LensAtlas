"""Camera lens, 7 elements, 4.63 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-1.841, 0.01772, 0.08446, -0.4393, 1.437, -3.131, 4.644, -4.761, 3.377, -1.628, 0.5077, -0.08941, 0.004473, 0.001106, -0.0001477),
    2: (-39.339, -0.03101, 0.1602, -1.057, 4.631, -13.8, 29.03, -44.18, 49.08, -39.7, 23.08, -9.365, 2.515, -0.4009, 0.02871),
    3: (20.061, -0.05988, 0.117, -0.5968, 4.13, -18.38, 53.84, -108.8, 155.9, -160.1, 117.3, -60.01, 20.38, -4.131, 0.3786),
    4: (12.853, -0.02989, -0.03397, 0.3516, 0.7408, -14.03, 67.24, -186.4, 342.8, -438.6, 395.5, -247.9, 103.3, -25.81, 2.932),
    5: (18.025, -0.04765, 0.9203, -13.13, 111.9, -620.3, 2357.0, -6333.0, 12220.0, -16970.0, 16820.0, -11600.0, 5281.0, -1428.0, 173.5),
    6: (-99.0, -0.009035, -0.3539, 4.491, -33.74, 165.6, -561.5, 1356.0, -2365.0, 2979.0, -2683.0, 1682.0, -695.8, 170.7, -18.78),
    7: (43.687, -0.112, 0.1226, 0.1021, -6.074, 41.59, -157.3, 384.7, -642.9, 749.3, -608.5, 337.0, -121.0, 25.29, -2.318),
    8: (-99.0, -0.1121, 0.01764, 0.8146, -5.948, 23.48, -61.07, 110.7, -143.0, 132.6, -87.51, 40.12, -12.14, 2.175, -0.1748),
    9: (-28.613, -0.1637, 0.06907, -0.2576, 2.337, -8.806, 19.31, -27.97, 28.1, -19.92, 9.929, -3.403, 0.7624, -0.1004, 0.005887),
    10: (0.963, -0.1945, -0.07987, 0.65, -1.55, 2.342, -2.437, 1.747, -0.8275, 0.2269, -0.0147, -0.01268, 0.004699, -0.0007031, 4.095e-05),
    11: (5.362, 0.01397, -0.08424, 0.1495, -0.2272, 0.2712, -0.2473, 0.1629, -0.07559, 0.02454, -0.00552, 0.0008412, -8.281e-05, 4.752e-06, -1.207e-07),
    12: (-5.873, 0.04292, 0.04424, -0.1606, 0.2749, -0.2923, 0.2015, -0.09445, 0.03104, -0.007244, 0.001197, -0.0001371, 1.034e-05, -4.626e-07, 9.294e-09),
    13: (-0.124, -0.1952, 0.08606, -0.01347, -0.004322, 0.003156, -0.0009361, 0.0001731, -2.191e-05, 1.957e-06, -1.236e-07, 5.423e-09, -1.573e-10, 2.715e-12, -2.114e-14),
    14: (-5.639, -0.1121, 0.06581, -0.02859, 0.009215, -0.002187, 0.0003798, -4.857e-05, 4.615e-06, -3.274e-07, 1.723e-08, -6.558e-10, 1.71e-11, -2.727e-13, 1.996e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9231, 0.6946, 1.544),  # 1
    (5.6905, 0.1001, None),
    (7.9596, 0.22, 1.671),
    (4.4687, 0.1585, None),
    (10.7047, 0.3226, 1.535),  # 5
    (-29.2387, 0.2937, None),
    (-11.3596, 0.22, 1.671),
    (-68.6463, 0.2904, None),
    (5.142, 0.22, 1.614),
    (4.7713, 0.3713, None),  # 10
    (6.1977, 0.412, 1.567),
    (-5.7288, 0.81, None),
    (18.7357, 0.5374, 1.535),
    (1.6676, 0.2, None),
    (0.0, 0.11, 1.517),  # 15
    (0.0, 0.5394, None),  # 16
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
