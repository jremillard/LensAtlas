"""Miniature camera lens, 6 elements, 4.6 mm, f/2.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.5532, 0.062435, -0.013503, 0.11755, -0.33913, 0.59746, -0.64872, 0.42735, -0.15622, 0.023871),
    2: (4.5451, -0.029075, 0.19762, -0.59843, 0.95303, -0.17343, -2.191, 3.838, -2.7397, 0.74271),
    3: (-4.6718, -0.050423, 0.14566, 0.36093, -4.4543, 18.275, -41.046, 52.939, -36.764, 10.682),
    4: (-3.3294, 0.02202, 0.33557, -1.3331, 0.013577, 39.988, -221.91, 571.24, -736.31, 384.44),
    6: (95.0, -0.057897, -0.52816, 4.8527, -27.341, 98.595, -225.24, 317.68, -252.31, 86.328),
    7: (94.9999, -0.069838, 0.10599, -0.75714, 3.3675, -8.5307, 13.431, -12.462, 6.1311, -1.1677),
    8: (44.7196, 0.025238, -0.19625, 0.35042, -0.38447, 0.26881, -0.1051, 0.016568, 0.0013776, -0.00055803),
    9: (0.9612, 0.076038, -0.26522, 0.28852, -0.12231, -0.028471, 0.062402, -0.03216, 0.0076018, -0.00070321),
    10: (67.0729, 0.044389, -0.16889, 0.047788, 0.050021, -0.036573, 0.0031896, 0.0037604, -0.0011927, 0.00010404),
    11: (3.0326, 0.037775, -0.012752, -0.077224, 0.094344, -0.05161, 0.015599, -0.0026443, 0.00023287, -8.1648e-06),
    12: (-1.4361, 0.036652, 0.0033641, -0.0008065, -3.4091e-05, 5.2483e-07, 5.3276e-07, 3.4165e-08, 3.5466e-09, 9.7224e-11),
    13: (90.6728, -0.0079851, 0.0026587, -0.00084644, 0.00012708, -5.5743e-06, -4.5512e-07, 4.3894e-09, 3.3374e-10, -4.1432e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4746, 0.8254, 1.55),  # 1
    (11.8787, 0.03, None),
    (4.8466, 0.23, 1.67),
    (2.0063, 0.1593, None),
    (0.0, 0.2289, None),  # 5
    (-24.6124, 0.292, 1.54),
    (-9.3211, 0.6332, None),
    (-12.1065, 0.4228, 1.64),
    (-4.3212, 0.2474, None),
    (225.8497, 0.4727, 1.55),  # 10
    (-4.8053, 0.2582, None),
    (-1.4291, 0.21, 1.54),
    (-26.3417, 0.8, None),  # 13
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
