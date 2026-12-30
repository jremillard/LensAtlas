"""Miniature camera lens, 6 elements, 5.18 mm, f/2.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.805255, 0.03394, 0.042357, -0.186735, 0.567629, -0.948738, 0.893679, -0.438975, 0.085225, 0.0),
    2: (0.231516, 0.007941, 0.032732, -0.125043, 0.264877, -0.309931, 0.170829, -0.041433, 0.003343, 0.0),
    3: (0.749858, 0.029587, 0.111283, 0.130731, -1.143529, 2.962423, -3.982922, 2.690128, -0.712788, 0.0),
    4: (10.0, -0.103542, 0.462557, -0.334346, -0.547535, 2.817662, -4.267172, 2.569727, -0.342539, 0.0),
    5: (0.0, -0.465097, 0.841756, -0.66678, 0.433373, -0.484927, 0.393581, -0.151385, 0.021696, 0.0),
    6: (0.0, -0.351097, 0.695337, -0.510106, 0.181153, -0.025525, -0.002657, 0.001262, -0.000107, 0.0),
    7: (-0.327507, -0.137905, 0.039918, 0.014958, 0.080229, -0.126227, 0.078374, -0.02416, 0.002975, 0.0),
    8: (0.931643, -0.120785, 0.006434, 0.045598, -0.026466, 0.028323, -0.021504, 0.006683, -0.000713, 0.0),
    9: (-7.873515, -0.019598, -0.258912, 0.319186, -0.263217, 0.192072, -0.098427, 0.026932, -0.002873, 0.0),
    10: (0.090826, 0.044283, -0.194897, 0.204235, -0.096895, 0.024332, -0.003354, 0.00024, -7e-06, 0.0),
    11: (15.991895, -0.25142, 0.159818, -0.049111, 0.008928, -0.00102, 7.1e-05, -3e-06, 0.0, 0.0),
    12: (-0.277581, -0.309234, 0.241318, -0.161637, 0.079981, -0.027632, 0.006376, -0.000922, 7.5e-05, -3e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4245, 0.6949, 1.546),  # 1
    (21.3719, 0.1453, None),
    (-13.8981, 0.23, 1.667),
    (5.987, 0.2005, None),
    (5.5554, 0.23, 1.644),  # 5
    (2.8779, 0.5528, None),
    (11.3944, 0.4277, 1.644),
    (-15.5182, 0.6339, None),
    (-4.2835, 0.35, 1.546),
    (-4.137, 0.1728, None),  # 10
    (11.8502, 0.4, 1.536),
    (2.3063, 0.6, None),
    (0.0, 0.21, 1.518),
    (0.0, 0.2572, None),  # 14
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
