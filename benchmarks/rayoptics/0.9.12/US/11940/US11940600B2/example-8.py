"""Wide-angle lens, 7 elements, 2.05 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-24.1318, 0.35502, -0.42623, 0.39414, -0.26591, 0.11711, -0.030078, 0.0033903, 0.0, 0.0),
    2: (24.9221, 0.94731, -1.3735, 1.799, -1.4321, -0.22334, 0.91601, -0.33081, 0.0, 0.0),
    3: (1.8549, 0.18576, -0.57219, 1.34, -2.6698, 2.8305, -1.9506, 1.1705, 0.0, 0.0),
    4: (4.6005, 0.18565, -0.66751, 7.5607, -46.262, 167.06, -320.38, 267.26, 0.0, 0.0),
    6: (3.148, 0.071881, -0.89891, 13.639, -130.6, 762.02, -2764.9, 6068.8, -7380.6, 3827.6),
    7: (4.4505, -0.43208, -0.18727, 6.7953, -55.858, 242.96, -634.9, 1015.1, -920.31, 362.85),
    8: (-99.0, -0.88762, 2.2133, -12.772, 65.292, -247.54, 628.37, -967.84, 813.26, -285.99),
    9: (-43.0028, -0.71122, 3.4232, -14.38, 40.289, -74.455, 91.568, -71.92, 32.426, -6.3214),
    10: (-66.1134, -0.3583, 3.0803, -14.844, 42.917, -78.88, 93.667, -69.713, 29.564, -5.4532),
    11: (-6.9718, -0.0085675, 1.0074, -6.6225, 21.392, -40.071, 45.26, -30.366, 11.142, -1.7223),
    12: (-3.6944, -0.067943, 0.84312, -5.3868, 17.825, -33.412, 37.124, -24.205, 8.5302, -1.2488),
    13: (-0.2103, -0.36798, 1.712, -4.5556, 8.4603, -10.249, 7.9575, -3.7737, 0.97963, -0.10465),
    14: (-8.2936, -0.37079, 0.34604, -0.2631, 0.020973, 0.19319, -0.23152, 0.1292, -0.03527, 0.0037546),
    15: (-3.3533, -0.2156, 0.21282, -0.16091, 0.085456, -0.031247, 0.0076511, -0.001193, 0.00010669, -4.1567e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.918, 0.3117, 1.54),  # 1
    (-32.2324, 0.2723, None),
    (1.9296, 0.3578, 1.64),
    (2.7305, 0.1885, None),
    (0.0, 0.0328, None),  # 5
    (3.2597, 0.6243, 1.55),
    (-2.3461, 0.078, None),
    (-13.8655, 0.24, 1.67),
    (3.6035, 0.024, None),
    (10.0292, 0.331, 1.55),  # 10
    (-6.9339, 0.0243, None),
    (-9.5622, 0.5955, 1.55),
    (-1.3727, 0.2452, None),
    (1.0579, 0.438, 1.54),
    (0.6615, 0.5315, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.522, None),  # 17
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
