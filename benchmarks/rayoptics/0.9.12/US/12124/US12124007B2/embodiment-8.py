"""Miniature camera lens, 8 elements, 4.56 mm, f/1.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0229, 0.0011489, -0.019246, 0.068031, -0.14288, 0.18136, -0.14351, 0.068932, -0.018477, 0.0021123),
    2: (-12.6964, -0.021835, 0.00061607, -0.0035037, 0.036967, -0.062914, 0.0513, -0.022213, 0.0045604, -0.00025119),
    3: (-82.8316, -0.012747, 0.00060575, 0.036981, -0.065007, 0.098935, -0.11228, 0.079793, -0.030896, 0.00504),
    4: (-4.5692, -0.0065113, 0.0017261, -0.0085706, 0.053778, -0.13416, 0.15364, -0.10144, 0.035639, -0.0053115),
    5: (-3.5763, -0.054787, -0.025212, 0.071067, -0.27648, 0.61987, -0.82887, 0.65387, -0.27982, 0.04962),
    6: (-1.3189, -0.040816, 0.033249, -0.21736, 0.7685, -1.618, 2.1327, -1.6879, 0.7366, -0.1355),
    7: (99.0, -0.03034, 0.0082779, -0.059099, 0.099856, -0.074634, -0.050494, 0.14097, -0.10175, 0.026464),
    8: (-10.0907, -0.033768, -0.0053227, -0.0050467, -0.0054231, 0.021888, -0.03576, 0.029515, -0.012544, 0.0022552),
    9: (99.0, -0.035316, 0.0046405, -0.14013, 0.36019, -0.48627, 0.377, -0.17002, 0.041312, -0.0041508),
    10: (-99.0, 0.0048682, -0.11769, 0.12953, -0.082839, 0.028467, -0.0033729, -0.00067206, 0.00023269, -1.8718e-05),
    11: (-99.0, 0.055088, -0.13075, 0.10136, -0.056216, 0.01908, -0.0035576, 0.00031439, -5.1928e-06, -6.6048e-07),
    12: (9.3249, -0.012501, -0.0091449, -0.0011839, 0.0018308, -0.00073127, 0.00016666, -2.0712e-05, 1.1709e-06, -1.5565e-08),
    13: (-0.586, -0.24962, 0.091544, -0.020127, 0.0032693, -0.00042181, 4.1678e-05, -2.8404e-06, 1.1489e-07, -2.0438e-09),
    14: (-0.7876, -0.2196, 0.099887, -0.038053, 0.010286, -0.001819, 0.00020324, -1.3756e-05, 5.1356e-07, -8.1025e-09),
    15: (7.2972, -0.0071962, -0.0024685, 0.00075858, -8.4147e-05, 5.0635e-06, -1.7704e-07, 3.5761e-09, -3.8677e-11, 1.7338e-13),
    16: (-0.4499, -0.016259, 0.0010916, -0.00016595, 2.6566e-05, -1.9403e-06, 7.2335e-08, -1.4586e-09, 1.5224e-11, -6.4688e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8073, 0.7963, 1.54),  # 1
    (7.4951, 0.0924, None),
    (9.8432, 0.25, 1.64),
    (4.1365, 0.1051, None),
    (4.1156, 0.2517, 1.68),  # 5
    (3.9539, 0.1921, None),
    (14.4964, 0.5574, 1.55),
    (-12.1855, 0.405, None),
    (-123.6643, 0.3954, 1.64),
    (-200.9093, 0.1667, None),  # 10
    (9.0345, 0.4334, 1.68),
    (8.7429, 0.2875, None),
    (3.0437, 0.4736, 1.54),
    (2.012, 0.2078, None),
    (20.1463, 0.3, 1.68),  # 15
    (5.6988, 0.276, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.0989, None),  # 18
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
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
print(json.dumps(out))
