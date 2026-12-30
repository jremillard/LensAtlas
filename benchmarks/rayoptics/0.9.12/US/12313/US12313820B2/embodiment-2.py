"""Wide-angle lens, 6 elements, 2.13 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, 0.18354, -0.1335, 0.083515, -0.038824, 0.012792, -0.0028824, 0.00042248, -3.6252e-05, 1.3728e-06),
    3: (0.0, 0.21501, -0.10678, -0.028054, 0.13749, -0.14938, 0.080803, -0.023837, 0.0036878, -0.00023548),
    4: (0.0, -0.10677, -0.066991, -0.30152, 0.76587, -0.66361, 0.23279, 0.35015, -0.62528, 0.28195),
    5: (0.0, -0.03759, -0.16113, 0.25995, -1.0876, 17.062, -87.016, 222.92, -287.54, 149.13),
    6: (0.0, -0.010831, -0.61853, 12.0, -141.68, 999.8, -4344.2, 11345.0, -16327.0, 9938.9),
    7: (0.0, -0.21291, -0.21931, 2.5107, -20.923, 99.637, -292.01, 514.38, -500.61, 206.01),
    8: (0.0, -0.48005, 0.69295, -4.1866, 16.58, -43.193, 71.091, -69.011, 34.68, -6.3815),
    9: (0.0, -0.35209, 0.61912, -1.7211, 3.9792, -6.1379, 6.0909, -3.7172, 1.2691, -0.18566),
    10: (0.0, -0.13224, 0.32881, -0.85274, 1.7468, -2.3582, 1.9787, -1.0034, 0.285, -0.035105),
    11: (-1.0, 0.33015, -0.51139, 0.65934, -0.64034, 0.4371, -0.184, 0.038835, -0.0016802, -0.00042576),
    12: (-30.0, -0.057805, -0.034866, 0.046702, -0.022933, 0.0063003, -0.0010312, 9.9318e-05, -5.1633e-06, 1.1043e-07),
    13: (-4.4928, -0.069433, 0.022956, -0.0044333, 0.00031308, 4.5975e-05, -1.3159e-05, 1.3308e-06, -6.23e-08, 1.0527e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.837, None),  # 1
    (-24.179, 0.309, 1.5352),
    (3.149, 0.982, None),
    (2.331, 0.325, 1.6049),
    (3.998, 0.271, None),  # 5
    (6.268, 0.518, 1.5352),
    (-2.205, 0.285, None),
    (-46.24, 0.28, 1.6713),
    (4.525, 0.112, None),
    (-22.339, 1.146, 1.5352),  # 10
    (-0.81, 0.397, None),
    (5.639, 0.28, 1.5983),
    (0.863, 0.445, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.44, None),  # 15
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
