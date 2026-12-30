"""Miniature camera lens, 6 elements, 4.122 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.58637, 0.00068793, -0.016664, -0.022535, 0.0064041, 0.0015707, 0.011784, -0.017671),
    2: (-7.5173, -0.14764, 0.092814, -0.022447, -0.019355, 0.017625, 0.0034639, -0.018548),
    3: (17.161, -0.16598, 0.17993, -0.050835, -0.01139, 0.01599, 0.0057972, -0.016882),
    4: (5.0033, -0.051541, 0.07999, -0.027531, 0.016112, -0.0315, 0.04371, -0.02536),
    5: (0.0, -0.051847, -0.0011555, -0.016871, -0.018905, 0.029028, -0.02308, 0.01167),
    6: (-10.227, -0.062873, -0.02415, 0.002399, 0.003668, -0.013306, 0.0088513, -0.0018491),
    7: (-46.286, -0.12409, 0.07169, -0.013664, -5.7888e-05, 0.0025171, -0.0012757, 0.00015636),
    8: (-33.481, -0.12141, 0.060532, -0.00091489, -0.0020936, -0.00032043, 0.00011157, -1.3215e-06),
    9: (-4.6341, -0.064138, 0.0030843, -0.00079059, -0.0011528, 0.00056795, -0.00018832, 2.321e-05),
    10: (0.0, 0.040575, -0.032166, 0.0089778, -0.0015514, 0.0001784, -1.5711e-05, 9.0275e-07),
    11: (-1.6367, 0.022815, -0.015538, 0.005838, -0.00098754, 8.9884e-05, -4.2387e-06, 7.0028e-08),
    12: (-151.13, 0.0061013, -0.0082492, 0.0026598, -0.00051099, 5.2729e-05, -2.6663e-06, 5.7411e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.895, 0.431, 1.5439),  # 1
    (5.847, 0.085, None),
    (6.443, 0.376, 1.6448),
    (3.193, 0.336, None),
    (13.274, 0.595, 1.713),  # 5
    (-5.097, 0.357, None),
    (-4.437, 0.337, 1.7174),
    (-18.217, 0.282, None),
    (2.796, 0.55, 1.5352),
    (-16.895, 0.866, None),  # 10
    (-1.331, 0.2, 1.5352),
    (-13.776, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.14, None),  # 14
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
