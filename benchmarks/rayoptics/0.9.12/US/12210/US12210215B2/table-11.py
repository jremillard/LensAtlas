"""Miniature camera lens, 7 elements, 4.32 mm, f/1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.7789, 0.0158, 0.0244, -0.0393, 0.0357, 0.0042, -0.0324, 0.0222, -0.0051, 0.0),
    2: (47.441, -0.0594, 0.1276, -0.1968, 0.2414, -0.2248, 0.1343, -0.0437, 0.0056, 0.0),
    3: (1.5303, -0.1427, 0.262, -0.2575, 0.0999, 0.0847, -0.1268, 0.0638, -0.0121, 0.0),
    4: (-0.5218, -0.0893, 0.1152, 0.2315, -1.0487, 1.8371, -1.7096, 0.8384, -0.1681, 0.0),
    5: (0.0, -0.0664, 0.0267, -0.0848, 0.11, -0.1037, 0.0508, -0.0058, -0.0011, 0.0),
    6: (0.0, -0.098, 0.0295, 0.0073, -0.1441, 0.2445, -0.2359, 0.1222, -0.0253, 0.0),
    7: (25.638, -0.1292, -0.1525, 0.3312, -0.5486, 0.6951, -0.5835, 0.2684, -0.0499, 0.0),
    8: (-99.0, 0.0154, -0.3791, 0.5384, -0.6761, 0.7145, -0.4636, 0.1557, -0.0206, 0.0),
    9: (-70.99, -0.0737, 0.2143, -0.6477, 0.79, -0.4841, 0.1565, -0.0253, 0.0016, 0.0),
    10: (1.4784, 0.1155, -0.1988, 0.1214, -0.0392, 0.0079, -0.0011, 0.0001, -5e-06, 0.0),
    11: (-99.0, 0.112, -0.1646, 0.1114, -0.0519, 0.0148, -0.0024, 0.0002, -7e-06, 0.0),
    12: (-3.0236, 0.1148, -0.1161, 0.0628, -0.0227, 0.0055, -0.0008, 7e-05, -2e-06, 0.0),
    13: (-2.6326, -0.0907, -0.0446, 0.0634, -0.0255, 0.0054, -0.0006, 4e-05, -1e-06, 0.0),
    14: (-1.0849, -0.259, 0.1596, -0.0758, 0.0264, -0.0064, 0.001, -0.0001, 6e-06, -2e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7649, 0.67447, 1.546),  # 1
    (12.91258, 0.09408, None),
    (5.8, 0.2, 1.667),
    (2.67089, 0.39627, None),
    (8.07519, 0.36814, 1.546),  # 5
    (7.93346, 0.17525, None),
    (6.76802, 0.25509, 1.546),
    (67.28635, 0.23581, None),
    (-3.06032, 0.44303, 1.667),
    (-4.67357, 0.10084, None),  # 10
    (5.00074, 0.64924, 1.546),
    (-1.88916, 0.31795, None),
    (-3.74676, 0.3, 1.546),
    (1.7737, 0.20656, None),
    (0.0, 0.11, 1.518),  # 15
    (0.0, 0.77297, None),  # 16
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
