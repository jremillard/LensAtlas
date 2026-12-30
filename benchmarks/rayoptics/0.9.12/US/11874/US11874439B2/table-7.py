"""Wide-angle lens, 7 elements, 1.35 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.067  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-28.7957, 0.059829, -0.02641, 0.008571, -0.00194, 0.000305, -3.3e-05, 2.29e-06, -9.4e-08, 1.71e-09),
    2: (7.8269, 0.25563, -0.18247, 0.032524, 0.11931, -0.17442, 0.14246, -0.07547, 0.022759, -0.00288),
    3: (99.0, 0.038009, -0.207, 0.54698, -0.82943, 0.75785, -0.42911, 0.14842, -0.02891, 0.00244),
    4: (66.7728, -0.13239, 1.1502, -3.5767, 5.6653, -4.3223, 0.3853, 1.8282, -1.2553, 0.27047),
    5: (1.5594, -0.11963, 1.3243, -4.5046, 10.371, -24.037, 52.994, -77.676, 61.364, -19.917),
    6: (3.4102, 0.15181, -0.31505, 7.7217, -61.632, 289.41, -802.11, 1299.1, -1114.0, 375.08),
    8: (-0.0424, 0.057353, -0.49529, 6.1017, -43.609, 190.85, -519.86, 858.33, -783.56, 302.15),
    9: (1.5081, -0.60762, 1.3874, 0.22547, -21.436, 87.572, -181.03, 215.69, -139.29, 37.135),
    10: (-99.0, -1.2014, 2.626, -2.9264, -11.045, 55.244, -130.62, 198.01, -171.02, 61.504),
    11: (-18.3922, -0.62831, 1.7888, -3.2098, 1.9431, 4.2995, -11.335, 12.068, -6.503, 1.4557),
    12: (-27.8123, -0.41995, 1.7, -4.7396, 8.7902, -10.256, 7.3405, -2.985, 0.54104, -0.00724),
    13: (0.0424, -0.1373, 0.61448, -1.382, 2.3111, -2.9002, 2.6581, -1.5371, 0.47847, -0.06036),
    14: (-3.9041, -0.45045, 0.11577, -0.17844, 0.75218, -1.1484, 0.85353, -0.33788, 0.068989, -0.00575),
    15: (-2.545, -0.37605, 0.33266, -0.19833, 0.086629, -0.02933, 0.007541, -0.00134, 0.00014, -6.4e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.9232, 1.2473, 1.54),  # 1
    (4.63, 0.8047, None),
    (-84.1367, 0.7901, 1.65),
    (11.6454, 0.01, None),
    (1.597, 0.4768, 1.65),  # 5
    (2.5161, 0.3185, None),
    (0.0, 0.0901, None),
    (2.1462, 0.7424, 1.55),
    (-2.2843, 0.0954, None),
    (80.0, 0.23, 1.67),  # 10
    (1.4589, 0.0112, None),
    (1.9993, 0.7967, 1.55),
    (-1.7068, 0.6246, None),
    (0.8086, 0.2533, 1.54),
    (0.6159, 0.379, None),  # 15
    (0.0, 0.3, 1.52),
    (0.0, 0.1, None),  # 17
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
