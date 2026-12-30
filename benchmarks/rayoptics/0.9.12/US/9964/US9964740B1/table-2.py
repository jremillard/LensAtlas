"""Miniature camera lens, 5 elements, 5.364 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.028031, -0.0065368, 0.010589, -0.016376, 0.010918, -0.0016855, -0.00090514, 0.00034812),
    2: (300.0, 0.012117, -0.00066422, 0.019159, -0.011185, -0.00015835, -0.00024142, -1.4983e-05),
    3: (47.091, 0.029976, 0.010301, 0.0056585, -0.0033961, -0.0048888, -0.0047476, 0.0031877),
    4: (10.13, 0.020273, 0.021928, 0.014248, -0.022937, 0.00039406, 0.018496, -0.0080593),
    5: (-299.8, -0.0025153, 0.012178, 0.027506, 0.0088292, 0.0019058, 0.00049803, 0.0093173),
    6: (-236.49, -0.035951, 0.014495, -0.0016603, 0.028727, 6.7832e-05, -0.043498, 0.050609),
    7: (5.7421, -0.12621, -0.028686, -0.029046, -0.014172, -0.0022905, -0.019958, 0.0096325),
    8: (28.987, -0.064465, 0.0077653, -0.013952, 0.0038401, 0.0016749, 0.00086871, -0.00022939),
    9: (-0.12051, -0.0068791, 0.006951, -0.00015206, -0.00018825, 3.9015e-05, 1.3562e-05, -3.0129e-06),
    10: (11.533, -0.028783, 0.0024127, -0.00083612, 0.00020886, -1.1159e-05, -4.6314e-06, 9.842e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.561, 0.892, 1.5441),  # 1
    (-77.83669, 0.11, None),
    (-14.42518, 0.27, 1.6614),
    (3.61712, 0.572, None),
    (17.33969, 0.265, 1.6614),  # 5
    (-13.89618, 0.591, None),
    (-4.18096, 0.25, 1.5441),
    (-7.67913, 1.113, None),
    (-2.6332, 0.336, 1.5441),
    (-10.10826, 0.2, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.29, None),  # 12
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
