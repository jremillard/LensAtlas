"""Miniature camera lens, 7 elements, 5.444 mm, f/1.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.0284, 0.016304, 0.0055506, -0.0073134, 0.014222, -0.016473, 0.011521, -0.00473, 0.0010532, -0.00010071),
    2: (-61.59, 0.025316, -0.041815, 0.090272, -0.14693, 0.15155, -0.096921, 0.037207, -0.007842, 0.00069524),
    3: (89.986, 0.0062715, 0.00047858, 0.018724, -0.019978, 0.0097308, 0.00021873, -0.0022676, 0.00094726, -0.00012464),
    4: (71.942, 0.014775, -0.0084898, 0.044196, -0.058506, 0.056291, -0.044712, 0.028558, -0.011431, 0.0020687),
    5: (-300.0, -0.044778, 0.023271, -0.12853, 0.314, -0.45558, 0.40165, -0.21186, 0.061942, -0.0077326),
    6: (-690.34, -0.041448, 0.015105, -0.063376, 0.11531, -0.12219, 0.07607, -0.026002, 0.00427, -0.0002096),
    7: (-1200.0, -0.056569, 0.055875, -0.15925, 0.25519, -0.24516, 0.14231, -0.047945, 0.0085971, -0.00063509),
    8: (-399.5, -0.061878, 0.051837, -0.115, 0.14324, -0.10603, 0.047294, -0.01226, 0.0016945, -9.6612e-05),
    9: (-3.5609, -0.043182, 0.023792, -0.011395, -0.0020909, 0.0038982, -0.001779, 0.00041306, -4.8134e-05, 2.2153e-06),
    10: (4.6302, -0.1172, 0.081799, -0.044086, 0.016644, -0.0048942, 0.001072, -0.00015059, 1.1513e-05, -3.5659e-07),
    11: (-1.8848, -0.036585, -0.008631, -0.0022016, 0.00084531, 0.00012975, -6.6499e-05, 8.8824e-06, -5.2515e-07, 1.1937e-08),
    12: (-5.5634, 0.069052, -0.068781, 0.023397, -0.0049168, 0.0007313, -7.7092e-05, 5.351e-06, -2.1442e-07, 3.7094e-09),
    13: (-3.0746, -0.041396, 0.019396, -0.0044949, 0.00077235, -0.00010015, 8.9856e-06, -5.0967e-07, 1.6248e-08, -2.2072e-10),
    14: (-274.93, -0.034593, 0.015122, -0.005175, 0.0011378, -0.00015928, 1.4087e-05, -7.5815e-07, 2.2584e-08, -2.8488e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.954, 0.901, 1.4959),  # 1
    (6.502, 0.198, None),
    (39.715, 0.25, 1.67),
    (11.877, 0.386, None),
    (30.65, 0.2, 2.1552),  # 5
    (26.922, 0.282, None),
    (-56.332, 0.34, 1.4959),
    (88.254, 0.388, None),
    (7.908, 0.399, 1.5584),
    (12.302, 0.324, None),  # 10
    (1.843, 0.313, 1.5168),
    (3.135, 1.016, None),
    (-2.051, 0.37, 1.5168),
    (-186.366, 0.3, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.262, None),  # 16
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
