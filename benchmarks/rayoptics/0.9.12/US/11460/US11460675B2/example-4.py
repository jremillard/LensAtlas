"""Miniature camera lens, 7 elements, 7.6 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.6542, 0.003605, 0.004845, 0.0002438, -0.006635, 0.008275, -0.004936, 0.001613, -0.0002752, 1.867e-05),
    3: (0.0, -0.02208, 0.04662, -0.03533, 0.008881, 0.008245, -0.008521, 0.003505, -0.0007272, 6.191e-05),
    4: (-1.103, -0.04583, 0.0526, -0.0422, 0.01397, 0.006543, -0.008381, 0.003502, -0.0007023, 5.741e-05),
    5: (-3.129, -0.003092, 0.01648, -0.03428, 0.05852, -0.0635, 0.04275, -0.017, 0.003638, -0.0003199),
    6: (0.0, 0.01922, -0.01649, 0.03003, -0.02187, 0.003335, 0.006622, -0.004783, 0.001311, -0.000132),
    7: (0.0, -0.01177, 0.02833, -0.05718, 0.07206, -0.0513, 0.01912, -0.002181, -0.0006695, 0.0001711),
    8: (0.0, -0.04389, 0.002911, -0.01163, 0.01459, -0.009492, 0.001146, 0.002123, -0.001162, 0.0001894),
    9: (0.0, -0.03798, 0.009842, -0.008309, -0.006789, 0.01907, -0.01664, 0.007491, -0.001749, 0.0001689),
    10: (0.0, -0.07911, 0.03437, -0.01733, -0.0009883, 0.006926, -0.004013, 0.001006, -0.0001032, 1.515e-06),
    11: (0.0, -0.08547, 0.04806, -0.02641, 0.004863, 0.003372, -0.002488, 0.0006954, -9.305e-05, 4.937e-06),
    12: (0.0, 0.04212, 6.244e-05, -0.01368, 0.00802, -0.002654, 0.0005707, -8.149e-05, 6.84e-06, -2.366e-07),
    13: (0.0, -0.001726, 0.0156, -0.009902, 0.00242, -0.0002291, -1.647e-05, 6.108e-06, -5.525e-07, 1.775e-08),
    14: (-1.447, -0.0288, 0.01054, -0.00662, 0.002216, -0.0004587, 5.899e-05, -4.487e-06, 1.837e-07, -3.117e-09),
    15: (0.0, -0.002852, -0.002414, -0.001523, 0.0007357, -0.0001544, 1.813e-05, -1.209e-06, 4.267e-08, -6.207e-10),
    16: (-0.9412, -0.09852, 0.03072, -0.007603, 0.001257, -0.000131, 8.55e-06, -3.399e-07, 7.547e-09, -7.191e-11),
    17: (-5.79, -0.04618, 0.01232, -0.002638, 0.0003705, -3.273e-05, 1.82e-06, -6.213e-08, 1.193e-09, -9.894e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.661, None),  # 1
    (2.485, 0.723, 1.5445),
    (6.983, 0.052, None),
    (3.638, 0.248, 1.6707),
    (2.656, 0.151, None),  # 5
    (7.272, 0.65, 1.5445),
    (16.316, 0.343, None),
    (20.488, 0.362, 1.5445),
    (32.109, 1.181, None),
    (0.0, 0.39, 1.6707),  # 10
    (0.0, 0.058, None),
    (-4.608, 0.468, 1.5348),
    (-28.593, 0.049, None),
    (2.99, 0.432, 1.5348),
    (4.124, 0.424, None),  # 15
    (3.079, 0.833, 1.5348),
    (2.363, 0.4, None),
    (0.0, 0.21, 1.5168),
    (0.0, 1.203, None),  # 19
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
