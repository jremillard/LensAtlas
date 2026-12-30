"""Miniature camera lens, 7 elements, 3.92 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0872, 0.0085, 0.0157, -0.0318, 0.0507, -0.0457, 0.0214, -0.0042, 0.0, 0.0),
    2: (25.924, -0.1035, 0.4079, -0.9853, 1.3538, -1.1103, 0.5053, -0.1003, 0.0, 0.0),
    3: (-2.0252, -0.1329, 0.5024, -1.13, 1.5305, -1.218, 0.5394, -0.1043, 0.0, 0.0),
    4: (-0.1481, -0.094, 0.1762, -0.1747, -0.0182, 0.4162, -0.4298, 0.1625, 0.0, 0.0),
    5: (0.829, -0.1421, 0.1795, -0.2535, 0.4392, -0.4879, 0.3327, -0.0954, 0.0, 0.0),
    6: (6.8952, -0.1777, 0.1545, -0.1149, 0.1034, -0.051, 0.0095, -0.0002, 0.0, 0.0),
    7: (21.918, -0.0605, 0.0485, -0.0459, 0.0715, -0.0485, 0.0135, -0.0013, 0.0, 0.0),
    8: (25.736, -0.0682, 0.0239, -0.012, 0.0083, -0.0027, 0.0004, -2e-05, 0.0, 0.0),
    9: (1.6857, -0.1292, 0.2433, -0.407, 0.387, -0.2241, 0.0741, -0.011, 0.0, 0.0),
    10: (43.884, -0.107, 0.1148, -0.1454, 0.095, -0.0303, 0.0045, -0.0003, 0.0, 0.0),
    11: (-52.836, 0.0701, -0.2199, 0.2058, -0.1343, 0.0526, -0.0106, 0.0009, 0.0, 0.0),
    12: (0.0, -0.0577, -0.027, 0.0237, -0.0104, 0.0019, 0.0002, -0.0001, 2e-05, -6e-07),
    13: (-0.9427, -0.3217, 0.0977, -0.0029, -0.0058, 0.0017, -0.0002, 2e-05, -4e-07, 0.0),
    14: (-1.0048, -0.2798, 0.1282, -0.0461, 0.0122, -0.0022, 0.0002, -1e-05, 4e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5114, 0.4703, 1.547),  # 1
    (6.0961, 0.02, None),
    (1.7572, 0.1895, 1.66),
    (1.2936, 0.3871, None),
    (3.5767, 0.1, 1.66),  # 5
    (3.3323, 0.2006, None),
    (8.9505, 0.6399, 1.547),
    (-56.3031, 0.3491, None),
    (-8.7735, 0.149, 1.65),
    (-11.1487, 0.0575, None),  # 10
    (4.0153, 0.5539, 1.65),
    (3.7824, 0.2451, None),
    (1.9199, 0.5114, 1.537),
    (1.4533, 0.1829, None),
    (0.0, 0.11, None),  # 15
    (0.0, 0.5173, None),  # 16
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
