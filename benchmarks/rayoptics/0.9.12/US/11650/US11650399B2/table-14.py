"""Miniature camera lens, 7 elements, 3.99 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.1533, 0.001725, 0.015453, -0.03104, 0.049826, -0.04137, 0.018834, -0.00376, 0.0, 0.0),
    3: (99.0, 0.015204, 0.015654, -0.09343, 0.18583, -0.19139, 0.099669, -0.02068, 0.0, 0.0),
    4: (-8.9974, -0.0071067, 0.0010768, 0.003376, 0.003599, 0.001401, 1.72e-13, -1.6e-14, -1.5e-15, -1.3e-16),
    5: (2.84, -0.04637, 0.011812, 0.013471, -0.0418, 0.12825, -0.14454, 0.080093, 0.0, 0.0),
    6: (63.6685, -0.10066, 0.1484, -0.89789, 3.0484, -6.8506, 10.037, -9.051, 4.5561, -0.97325),
    7: (99.0, -0.19991, 0.31375, -1.4169, 3.8999, -7.242, 9.0139, -7.0252, 3.0572, -0.56114),
    8: (25.6581, -0.20165, 0.23211, -0.97484, 2.6402, -5.0474, 6.6115, -5.4152, 2.4395, -0.4522),
    9: (-35.4814, -0.12919, 0.12431, -0.25998, 0.39739, -0.41259, 0.29337, -0.13712, 0.037406, -0.00423),
    10: (-99.0, -0.071767, 0.15493, -0.21266, 0.17706, -0.0946, 0.032899, -0.00806, 0.001381, -0.00012),
    11: (-1.4505, 0.097981, -0.076954, 0.08085, -0.11229, 0.11041, -0.06315, 0.0203, -0.00342, 0.000236),
    12: (99.0, 0.081765, -0.13391, 0.036456, 0.020154, -0.0213, 0.008903, -0.00212, 0.000283, -1.6e-05),
    13: (-30.1238, 0.086159, -0.16471, 0.10721, -0.04294, 0.011623, -0.00207, 0.000217, -1e-05, 6.89e-08),
    14: (-99.0, -0.17655, 0.048995, 0.015298, -0.01266, 0.00352, -0.00053, 4.54e-05, -2.1e-06, 4.01e-08),
    15: (-5.9081, -0.14818, 0.080499, -0.03241, 0.010372, -0.00247, 0.000393, -3.8e-05, 2.02e-06, -4.5e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4036, None),  # 1
    (1.6678, 0.6142, 1.55),
    (17.2448, 0.025, None),
    (4.7416, 0.2304, 1.65),
    (2.551, 0.4277, None),  # 5
    (-15.0, 0.275, 1.55),
    (-16.2, 0.1401, None),
    (-7.2468, 0.4735, 1.65),
    (-7.9376, 0.3693, None),
    (-25.7141, 0.685, 1.55),  # 10
    (-1.5811, 0.0322, None),
    (26.5114, 0.3162, 1.65),
    (5.0704, 0.449, None),
    (56.4244, 0.2722, 1.55),
    (1.5514, 0.2163, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.4042, None),  # 17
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
