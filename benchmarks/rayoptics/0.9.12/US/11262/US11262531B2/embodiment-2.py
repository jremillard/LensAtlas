"""Miniature camera lens, 6 elements, 3.392 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-14.3, 0.563, -1.37, 2.65, -2.56, -0.545, 5.55, -8.95, 6.82, -2.0),
    2: (-8.09, -0.13, 0.0161, 0.0797, 0.493, -1.3, -0.37, 0.832, 0.584, -0.464),
    3: (-399.0, -0.304, 0.338, 0.628, -1.58, -3.94, 22.4, -36.2, 22.3, -3.48),
    4: (-228.0, -0.246, 0.182, 1.46, -3.71, -5.24, 52.7, -115.0, 106.0, -37.5),
    5: (396.0, -0.504, 0.148, 2.58, -11.7, 24.5, -14.1, -32.6, 59.3, -28.6),
    6: (4.44, -0.177, -0.218, 0.64, -0.799, 0.353, 0.27, -0.449, 0.225, -0.0402),
    7: (-400.0, 0.077, -0.084, 0.0519, 0.0339, -0.0237, -0.0288, 0.00722, 0.0151, -0.00624),
    8: (-17.3, -0.3, 0.627, -0.938, 1.0, -0.51, -0.00806, 0.123, -0.0479, 0.00574),
    9: (-400.0, -0.0429, -0.00221, 0.00141, 1.75e-06, 4.7e-05, 9.05e-05, 3.73e-05, 1.06e-06, -7.6e-06),
    10: (-367.0, -0.0737, 0.0444, -0.00763, -0.000868, 0.000128, 6.26e-05, 5.34e-06, -4.14e-08, -8.71e-07),
    11: (-128.0, -0.312, 0.19, -0.0555, 0.00911, -0.000658, -0.000244, 7.15e-05, 1.88e-06, -1.39e-06),
    12: (-9.59, -0.118, 0.0546, -0.0146, 0.00207, -3.53e-05, -3.67e-05, 3.54e-06, 2.61e-07, -3.71e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.606, 0.499, 1.5444),  # 1
    (3.53, 0.074, None),
    (381.436, 0.285, 1.5444),
    (-41.713, 0.254, None),
    (1103.683, 0.53, 1.661),  # 5
    (3.057, 0.104, None),
    (-14.979, 0.382, 1.7504),
    (-1.892, 0.377, None),
    (9.098, 0.29, 1.5444),
    (-14.097, 0.494, None),  # 10
    (3.655, 0.374, 1.5346),
    (1.156, 0.54, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.198, None),  # 14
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
