"""Miniature camera lens, 6 elements, 6.08 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.0831, -0.00016, -0.00127, 0.000523, 0.000435, -0.00069, 0.0, 0.0),
    3: (59.8981, -0.05502, 0.20808, -0.22809, 0.1159, -0.02302, 0.0, 0.0),
    4: (99.0, -0.07808, 0.30869, -0.32913, 0.17115, -0.03626, 0.0, 0.0),
    5: (1.7477, -0.00967, 0.20594, -0.20104, 0.21862, -0.1084, 0.0, 0.0),
    6: (7.5835, 0.049123, 0.036572, 0.14825, -0.06139, 0.012892, 0.0, 0.0),
    7: (-1.6441, 0.069186, -0.07784, 0.38918, -0.41047, 0.3225, 0.0, 0.0),
    8: (-99.0, -0.07402, -0.56642, 0.43379, 0.1353, -0.27838, 0.0, 0.0),
    9: (70.4244, 0.20713, -0.822, 0.96443, -0.54145, 0.12108, 0.0, 0.0),
    10: (99.0, 0.071455, 0.021471, -0.02096, 0.002689, 0.000118, 0.0, 0.0),
    11: (-13.09, -0.09426, 0.22293, -0.12239, 0.028113, -0.00249, 0.0, 0.0),
    12: (-50.9495, -0.25066, 0.17956, -0.09463, 0.031771, -0.00524, 0.000285, 7.9811e-06),
    13: (99.0, -0.16966, 0.076178, -0.0216, -0.00016, 0.00212, -0.0006, 5.7053e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6165, None),  # 1
    (1.5525, 0.9594, 1.55),
    (-21.7569, 0.05, None),
    (33.9687, 0.23, 1.67),
    (3.325, 0.3478, None),  # 5
    (4.39, 0.2312, 1.55),
    (2.6121, 0.4998, None),
    (-7.3269, 0.2, 1.55),
    (-20.1327, 0.05, None),
    (-1000.0, 0.2862, 1.65),  # 10
    (-20.0, 1.2317, None),
    (-3.6878, 0.5539, 1.55),
    (500.0, 0.2605, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3995, None),  # 15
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
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
