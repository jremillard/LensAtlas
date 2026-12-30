"""Miniature camera lens, 7 elements, 4.17 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-12.754, 0.21401, -0.2737, 0.1607, 0.27885, -0.92629, 1.1804, -0.82224, 0.30768, -0.048368),
    2: (-20.9505, -0.0037075, -0.11889, 0.27341, -0.61605, 0.94573, -0.90512, 0.52868, -0.17134, 0.023366),
    3: (-17.4829, -0.044386, 0.011337, -0.22221, 0.75126, -1.2785, 1.3986, -0.9548, 0.36524, -0.059426),
    4: (-16.1135, -0.05514, 0.15927, -0.7652, 1.896, -2.7261, 2.3711, -1.2304, 0.35142, -0.042385),
    5: (-90.0, -0.081149, 0.34171, -1.428, 3.6905, -6.0562, 6.2577, -3.9378, 1.3863, -0.21058),
    6: (-33.1413, 0.069306, -0.080939, 0.10633, -0.093708, -0.058466, 0.29887, -0.36853, 0.21824, -0.051559),
    7: (99.0, -0.04656, -0.031477, 0.13587, -0.27138, 0.29841, -0.175, 0.01367, 0.041549, -0.015133),
    8: (-99.0, -0.086436, -0.0050549, -0.0029597, 0.23263, -0.64365, 0.81359, -0.55072, 0.19603, -0.02983),
    9: (-99.0, -0.085305, 0.0021452, 0.0010101, 0.23423, -0.64378, 0.8136, -0.55072, 0.19603, -0.02983),
    10: (-657.5371, -0.074388, -0.05137, 0.073928, 0.004387, -0.065782, 0.048712, -0.0084768, -0.0032444, 0.00098257),
    11: (-95.8183, 0.18839, -0.46617, 0.64859, -0.73103, 0.59194, -0.32167, 0.10927, -0.020658, 0.0016457),
    12: (-32.883, 0.039513, -0.033869, -0.030299, 0.040837, -0.021455, 0.0060519, -0.00088857, 5.2537e-05, 1.0654e-07),
    13: (-2.9046, -0.26438, 0.14452, -0.060219, 0.017658, -0.0027432, 5.2366e-05, 4.6328e-05, -6.0041e-06, 2.2573e-07),
    14: (-4.2413, -0.12983, 0.070183, -0.030654, 0.0097019, -0.0021518, 0.00033215, -3.4357e-05, 2.1312e-06, -5.9159e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8638, 0.4733, 1.54),  # 1
    (3.9596, 0.1988, None),
    (5.2841, 0.479, 1.54),
    (-4.4598, 0.03, None),
    (-127.3, 0.2599, 1.66),  # 5
    (3.1001, 0.3344, None),
    (-49.4728, 0.252, 1.64),
    (-4.7887, 0.07, None),
    (-3.8881, 0.2882, 1.64),
    (-7.7744, 0.2795, None),  # 10
    (4.6353, 0.5054, 1.64),
    (6.0495, 0.3032, None),
    (2.1623, 0.5922, 1.54),
    (1.3359, 0.2851, None),
    (0.0, 0.3, 1.52),  # 15
    (0.0, 0.5491, None),  # 16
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
