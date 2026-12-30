"""Miniature camera lens, 6 elements, 3.86 mm, f/1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.6236, 0.06123, 0.0096914, -0.051005, 0.078296, -0.071415, 0.033084, -0.0069589),
    2: (-45.4431, -0.12414, 0.1644, -0.039313, -0.19603, 0.27475, -0.15843, 0.034275),
    3: (-24.007, -0.18033, 0.35444, -0.12398, -0.30374, 0.49972, -0.29791, 0.063553),
    4: (-15.8181, 0.021451, 0.15404, -0.015537, -0.11853, 0.10508, 0.051356, -0.028879),
    5: (-20.587, -0.12527, -0.00099046, 0.0075964, -0.10241, 0.2889, -0.36913, 0.19943),
    6: (-61.747, -0.085292, -0.032348, 0.0082299, -0.049017, 0.089898, -0.064413, 0.019961),
    7: (-69.4168, 0.026421, 0.019031, -0.059176, -0.0085956, 0.03639, -0.021129, 0.0043941),
    8: (-9.7152, -0.064075, 0.13629, -0.15878, 0.098196, -0.031266, 0.0042273, -0.00010927),
    9: (-80.0, 0.098044, -0.18956, 0.037191, 0.043633, -0.026347, 0.0056607, -0.00044081),
    10: (70.635, 0.18839, -0.34407, 0.21472, -0.074134, 0.015413, -0.0017953, 8.9108e-05),
    11: (-35.9696, -0.17275, 0.010926, 0.045365, -0.022304, 0.0047859, -0.00050298, 2.1086e-05),
    12: (-6.1878, -0.18744, 0.11148, -0.039727, 0.0084697, -0.001074, 7.4205e-05, -2.1123e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.679, 0.7766, 1.62),  # 1
    (6.1502, 0.0708, None),
    (4.8899, 0.24, 1.67),
    (2.7026, 0.3954, None),
    (21.5515, 0.508, 1.55),  # 5
    (21.3, 0.3689, None),
    (-11.7111, 0.513, 1.55),
    (-1.7262, 0.03, None),
    (-5158.9502, 0.35, 1.65),
    (49.9869, 0.0883, None),  # 10
    (4.4473, 0.3528, 1.54),
    (1.2479, 0.5091, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3371, None),  # 14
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
