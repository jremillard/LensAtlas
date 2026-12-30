"""Miniature camera lens, 5 elements, 3.45 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.5395, 0.016473, 0.1285, -1.1214, 4.9872, -14.036, 24.637, -26.239, 15.481, -3.8825),
    2: (-49.0069, -0.1393, 0.61923, -1.9367, 4.0248, -5.9817, 5.8633, -3.4409, 1.0636, -0.15447),
    3: (17.6127, -0.20231, 1.0066, -3.7282, 12.05, -31.061, 56.797, -67.212, 45.704, -13.535),
    4: (0.5415, -0.11226, 0.035972, 2.4902, -15.948, 55.115, -116.65, 150.2, -107.83, 33.062),
    5: (70.799, -0.17567, 0.51448, -4.0675, 20.382, -64.753, 129.3, -157.58, 107.12, -30.93),
    6: (-39.7518, -0.073347, -0.27507, 1.3827, -4.8018, 10.373, -14.218, 11.99, -5.6882, 1.1727),
    7: (14.1585, 0.045552, -0.24408, 0.62416, -1.3858, 1.9999, -1.7946, 0.96016, -0.27938, 0.034109),
    8: (-4.4138, -0.028461, -0.21072, 0.5321, -0.74258, 0.645, -0.33634, 0.10226, -0.016784, 0.001154),
    9: (-32.5104, -0.2649, 0.12756, -0.050523, 0.038172, -0.021257, 0.0066639, -0.0011824, 0.0001125, -4.4945e-06),
    10: (-5.7084, -0.1464, 0.10368, -0.059086, 0.02445, -0.0071084, 0.0013904, -0.00017334, 1.245e-05, -3.9195e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8511, 0.5694, 1.546),  # 1
    (-16.1318, 0.0536, None),
    (5.6131, 0.3, 1.666),
    (2.0151, 0.2309, None),
    (8.8643, 0.4873, 1.546),  # 5
    (-13.8626, 0.4502, None),
    (-6.7646, 0.7403, 1.536),
    (-0.8559, 0.0647, None),
    (23.3588, 0.4428, 1.546),
    (0.7688, 0.6599, None),  # 10
    (0.0, 0.2069, 1.517),
    (0.0, 0.2941, None),  # 12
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
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
