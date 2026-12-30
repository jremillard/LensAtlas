"""Miniature camera lens, 7 elements, 4.48 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.2847, 0.0142, 0.00959, -0.0643, 0.112, -0.123, 0.0852, -0.035, 0.00801, -0.000812),
    2: (-10.9592, -0.00352, -0.0373, -0.0132, 0.0701, -0.0525, 0.011, 0.00811, -0.00529, 0.000904),
    3: (-7.5228, 0.0442, -0.0586, 0.036, -0.0556, 0.163, -0.206, 0.137, -0.0485, 0.00727),
    4: (35.8438, -0.0548, 0.165, -0.928, 2.31, -3.24, 2.78, -1.43, 0.406, -0.048),
    5: (0.0, -0.103, 0.245, -0.838, 1.87, -2.39, 1.71, -0.596, 0.0381, 0.0206),
    6: (-1.9742, -0.0469, 0.0952, -0.00321, -0.318, 0.953, -1.48, 1.3, -0.6, 0.116),
    7: (0.0, -0.0737, 0.0357, -0.306, 1.13, -2.62, 3.75, -3.22, 1.52, -0.298),
    8: (50.0, -0.0368, -0.00783, -0.235, 0.735, -1.34, 1.53, -1.05, 0.399, -0.0638),
    9: (0.0, 0.00525, 0.113, -0.702, 1.59, -2.24, 1.97, -1.04, 0.299, -0.0365),
    10: (-46.2659, -0.134, 0.258, -0.531, 0.717, -0.666, 0.41, -0.156, 0.0325, -0.00285),
    11: (-4.3577, -0.125, 0.197, -0.331, 0.353, -0.263, 0.127, -0.0372, 0.00606, -0.00042),
    12: (0.0, -0.0866, 0.166, -0.193, 0.138, -0.0716, 0.0256, -0.00564, 0.000674, -3.33e-05),
    13: (-0.7927, 0.015, 0.0391, -0.0518, 0.0366, -0.0138, 0.00305, -0.000395, 2.83e-05, -8.66e-07),
    14: (0.0, 0.0119, -0.036, 0.0238, -0.00933, 0.00228, -0.000351, 3.28e-05, -1.68e-06, 3.51e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0848, 0.5042, 1.54),  # 1
    (3.8904, 0.1394, None),
    (2.7502, 0.5984, 1.55),
    (28.0918, 0.041, None),
    (9.9276, 0.2194, 1.67),  # 5
    (3.1287, 0.399, None),
    (73.8604, 0.4172, 1.55),
    (-9.6371, 0.2482, None),
    (-4.3581, 0.398, 1.67),
    (-3.7134, 0.2943, None),  # 10
    (5.8839, 0.4664, 1.55),
    (-5.5546, 0.3633, None),
    (-1.4847, 0.3028, 1.54),
    (18.9853, 0.5928, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.105, None),  # 16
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
