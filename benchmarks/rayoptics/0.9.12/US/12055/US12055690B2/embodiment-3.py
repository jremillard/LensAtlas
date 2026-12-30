"""Miniature camera lens, 6 elements, 3.384 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.022282, 0.023426, -0.51109, 4.9912, -27.729, 86.249, -147.6, 127.76, -43.287),
    2: (0.0, 0.87879, -3.6037, 9.5526, -16.316, 17.468, -12.039, 6.6973, -3.8413, 1.3538),
    3: (0.0, 0.88351, -4.2095, 11.545, -22.077, 30.264, -32.035, 26.266, -14.538, 3.8689),
    4: (0.0, 0.050246, -0.76254, 2.0437, -3.7649, 4.7792, -4.2946, 2.5752, -0.91009, 0.14341),
    5: (0.0, 0.10402, -1.0031, 2.8671, -5.5643, 7.1312, -5.9206, 2.9931, -0.81869, 0.091322),
    6: (0.0, 0.5084, -2.0549, 4.6236, -7.2009, 7.5745, -5.2533, 2.2833, -0.5567, 0.0574),
    7: (0.0, 0.52102, -1.5142, 2.7347, -3.3869, 2.75, -1.2763, 0.22838, 0.038188, -0.015495),
    8: (0.0, -0.12625, -0.18426, 0.33097, 0.026832, -0.66485, 0.91982, -0.58813, 0.18412, -0.022725),
    9: (0.0, 0.17208, -0.31857, 0.29687, -0.32311, 0.24494, -0.1099, 0.027872, -0.0036017, 0.00017402),
    10: (0.0, 0.7579, -0.82633, 0.48659, -0.21941, 0.097489, -0.040763, 0.011804, -0.0018548, 0.00011624),
    11: (-0.76961, -0.35504, -0.058984, 0.24196, -0.16601, 0.05495, -0.009758, 0.00091923, -3.0906e-05, -2.2663e-06),
    12: (-2.5991, -0.31293, 0.22453, -0.104, 0.031238, -0.0050456, 2.9186e-05, 0.00014038, -2.2028e-05, 1.1036e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.945, 1.297, 1.5355),  # 1
    (-1.253, 0.05, None),
    (-1.796, 0.26, 1.601),
    (3.113, 0.212, None),
    (2.288, 0.334, 1.6713),  # 5
    (5.576, 0.193, None),
    (-3.082, 0.585, 1.5429),
    (-4.619, 0.313, None),
    (1.885, 0.396, 1.54),
    (-5.658, 0.191, None),  # 10
    (1.213, 0.285, 1.641),
    (0.645, 0.408, None),
    (0.0, 0.21, 1.5163),
    (0.0, 0.61, None),  # 14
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
