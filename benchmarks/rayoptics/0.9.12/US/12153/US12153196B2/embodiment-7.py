"""Miniature camera lens, 8 elements, 3.48 mm, f/1.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.5601, 0.040917, -0.045677, 0.143, -0.28409, 0.34407, -0.26055, 0.12013, -0.031487, 0.0036041),
    2: (-25.1957, 0.018875, 0.02035, -0.31817, 0.61677, -0.63146, 0.38789, -0.14305, 0.028994, -0.00246),
    3: (-13.5282, 0.0059252, 0.098092, -0.70918, 1.4955, -1.6782, 1.1394, -0.46632, 0.10576, -0.010197),
    4: (5.0478, -0.040431, 0.019207, -0.050346, -0.51582, 1.9638, -2.9975, 2.362, -0.93794, 0.14762),
    5: (-62.1626, 0.39752, -1.897, 5.9762, -13.498, 20.412, -20.189, 12.535, -4.3993, 0.66087),
    6: (-11.5259, -0.22319, 0.90207, -3.0219, 6.4422, -9.3236, 8.8177, -5.0925, 1.6271, -0.22131),
    7: (-2.0187, -0.16202, 0.11418, 0.3218, -1.404, 2.1457, -1.7918, 0.86162, -0.21687, 0.022201),
    8: (99.0, -0.25064, 0.2768, 0.64977, -2.4705, 3.3203, -2.3901, 0.94812, -0.1832, 0.012535),
    9: (-14.1594, -0.25919, 0.94028, -0.64694, -1.8765, 4.7908, -5.0902, 2.9271, -0.88276, 0.10843),
    10: (13.4583, -0.24829, 1.614, -3.5295, 4.3058, -3.2547, 1.5319, -0.42954, 0.062875, -0.0031852),
    11: (-2.2594, -0.41355, 1.6115, -4.0193, 6.6949, -7.689, 5.8966, -2.8566, 0.78281, -0.091471),
    12: (-69.5965, -0.21337, 0.17281, -0.088844, 0.085417, -0.27902, 0.38158, -0.2519, 0.08304, -0.010925),
    13: (-20.1523, 0.2435, -0.9317, 1.5984, -1.8373, 1.271, -0.5123, 0.11423, -0.011856, 0.00030906),
    14: (-16.1059, 0.095533, -0.10256, 0.013112, 0.025792, -0.016431, 0.0038851, -0.0002184, -5.4452e-05, 6.8439e-06),
    15: (-1.0483, -0.45279, 0.35589, -0.12236, 0.01785, -0.0023876, 0.0015801, -0.00052921, 7.3205e-05, -3.6676e-06),
    16: (-8.4604, -0.23342, 0.17235, -0.086925, 0.0299, -0.0069107, 0.0010537, -0.0001013, 5.5299e-06, -1.299e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7606, 0.7312, 1.547),  # 1
    (5.6574, 0.1211, None),
    (7.0178, 0.2, 1.668),
    (3.1083, 0.1913, None),
    (2.1772, 0.2461, 1.547),  # 5
    (2.1668, 0.1175, None),
    (3.0699, 0.3817, 1.547),
    (500.0, 0.1181, None),
    (-3.2893, 0.2, 1.658),
    (-5.421, 0.0805, None),  # 10
    (4.5818, 0.3034, 1.658),
    (2.1077, 0.0967, None),
    (1.2747, 0.5503, 1.621),
    (3.418, 0.4305, None),
    (4.5955, 0.2589, 1.537),  # 15
    (1.5273, 0.1632, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.3397, None),  # 18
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
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
