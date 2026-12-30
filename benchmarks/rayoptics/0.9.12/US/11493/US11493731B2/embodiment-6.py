"""Miniature camera lens, 6 elements, 4.28 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.1021, -0.0070573, 0.011176, -0.039707, 0.065312, -0.047782, -0.010052, 0.04433, -0.029676, 0.0069296),
    3: (-98.5751, 7.7172e-05, 0.023642, -0.0083505, -0.094056, 0.29398, -0.44284, 0.38712, -0.18616, 0.03861),
    4: (-2.0071, -0.077769, 0.071821, -0.11669, 0.0893, 0.034182, -0.2117, 0.30374, -0.20707, 0.055537),
    5: (-0.7133, -0.063405, 0.088321, -0.33313, 1.2707, -3.2829, 4.9089, -3.6758, 0.94792, 0.095107),
    6: (99.0, 0.010275, 0.029561, 0.10226, -0.52115, 2.1031, -4.9949, 7.1077, -5.4151, 1.6541),
    7: (-43.6815, -0.018485, 0.040886, 0.02679, -0.17019, 0.85164, -1.7992, 2.0855, -1.225, 0.29198),
    8: (16.6533, -0.16086, 0.16176, -1.2522, 4.6065, -10.574, 15.01, -12.75, 5.8478, -1.1009),
    9: (67.5922, -0.088229, -0.18655, 0.81958, -3.1867, 7.359, -10.379, 8.8647, -4.2094, 0.8528),
    10: (2.6578, 0.078081, -0.25542, 0.91754, -2.8278, 5.0748, -5.7344, 4.1361, -1.7242, 0.31102),
    11: (-0.8605, 0.088312, -0.12283, 0.34686, -0.72137, 0.8269, -0.53354, 0.19558, -0.038235, 0.0031073),
    12: (-8.313, -0.026237, -0.011673, 0.0092744, -0.0021675, 0.00021849, 9.7006e-07, -2.7629e-06, 2.8675e-07, -1.0098e-08),
    13: (-27.3497, -0.0044742, -0.026658, 0.020555, -0.009331, 0.0027197, -0.00051555, 6.0934e-05, -4.0419e-06, 1.1427e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4507, None),  # 1
    (1.635, 0.7108, 1.55),
    (11.9996, 0.1, None),
    (3.9449, 0.2039, 1.67),
    (2.1369, 0.1197, None),  # 5
    (10.1853, 0.3721, 1.55),
    (-60.5004, 0.281, None),
    (-9.5898, 0.3438, 1.67),
    (-9.5696, 0.299, None),
    (-2.4027, 0.3451, 1.65),  # 10
    (-1.7574, 1.0006, None),
    (-4.3311, 0.2, 1.54),
    (3.7646, 0.1174, None),
    (0.0, 0.4499, 1.52),
    (0.0, 0.3287, None),  # 15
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
