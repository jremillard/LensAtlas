"""Wide-angle lens, 7 elements, 3.12 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-24.653, 0.04092, -0.016993, 0.0064816, -0.0024547, 0.00043491, -1.6554e-05, 0.0),
    2: (-61.316, 0.06103, -0.07071, 0.03326, -0.0086303, 0.0012154, 0.0, 0.0),
    3: (-7.0729, -0.0050886, -0.15482, 0.072983, 0.069565, -0.037959, 0.0, 0.0),
    4: (-5.1057, -0.0031072, -0.16211, 0.1926, -0.038814, 0.0, 0.0, 0.0),
    6: (-98.569, -0.060179, -0.073118, -0.072839, -0.070862, 0.0, 0.0, 0.0),
    7: (-0.93688, 0.0050482, -0.17671, 0.19012, -0.18841, 0.029148, 0.0, 0.0),
    8: (-2.5305, -0.10167, 0.060455, -0.033531, 0.025211, -0.018248, 0.0055491, 0.0),
    9: (-8.3658, -0.067642, 0.091711, -0.087922, 0.053739, -0.017873, 0.0025271, 0.0),
    10: (-3.2055, -0.18424, 0.15291, -0.083009, 0.11961, -0.084433, 0.027156, -0.0034967),
    11: (-3.8467, -0.39248, 0.62726, -0.74175, 0.527, -0.18046, 0.02311, 0.00030233),
    12: (1.8942, 0.16992, -0.045392, -0.086726, 0.095655, -0.043475, 0.0097742, -0.0008961),
    13: (-97.199, 0.061043, -0.05142, 0.014121, -0.0010385, -0.00024058, 5.3404e-05, -3.1744e-06),
    14: (-5.7316, -0.12456, 0.059353, -0.021154, 0.0048139, -0.00062599, 4.2626e-05, -1.1859e-06),
    15: (-4.1385, -0.084247, 0.035328, -0.011041, 0.0021873, -0.00026003, 1.6853e-05, -4.5698e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-10.455, 0.567, 1.534),  # 1
    (-22.8, 0.177, None),
    (3.605, 0.235, 1.669),
    (4.925, 0.235, None),
    (0.0, 0.045, None),  # 5
    (-45.613, 0.737, 1.544),
    (-1.408, 0.037, None),
    (4.217, 0.271, 1.66),
    (2.025, 0.583, None),
    (-1.932, 0.742, 1.544),  # 10
    (-0.788, 0.032, None),
    (-3.229, 0.394, 1.582),
    (-9077.218, 0.269, None),
    (1.936, 0.283, 1.544),
    (0.878, 0.55, None),  # 15
    (0.0, 0.21, 1.517),
    (0.0, 0.481, None),  # 17
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
print(json.dumps(out))
