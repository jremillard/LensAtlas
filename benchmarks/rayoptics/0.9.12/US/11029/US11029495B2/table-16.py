"""Miniature camera lens, 5 elements, 7.48 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0033, 0.0043842, -0.035289, 0.11149, -0.20532, 0.2344, -0.16701, 0.072376, -0.01742, 0.0017848),
    2: (-99.0, -0.032127, 0.094, -0.19129, 0.36893, -0.50379, 0.44824, -0.24683, 0.076258, -0.01011),
    4: (9.7933, -0.099563, 0.072506, 0.092447, -0.43885, 0.78989, -0.85206, 0.54601, -0.18978, 0.026388),
    5: (-0.1005, -0.074918, 0.36579, -1.8733, 7.6322, -19.517, 31.167, -30.215, 16.266, -3.73),
    6: (-11.046, -0.013755, -0.027306, 0.14305, -0.24936, 0.27886, -0.20358, 0.093199, -0.024234, 0.0027189),
    7: (-0.0711, -0.03128, 0.031504, -0.043938, 0.10172, -0.13053, 0.099166, -0.045283, 0.011525, -0.0012636),
    8: (17.6315, 0.020641, -0.11447, 0.17935, -0.17915, 0.11335, -0.045372, 0.011232, -0.0015758, 9.5894e-05),
    9: (-0.0504, 0.12976, -0.28338, 0.26887, -0.14967, 0.052802, -0.012322, 0.0019068, -0.00018026, 7.8363e-06),
    10: (-0.1735, 0.0404, -0.17252, 0.1852, -0.093089, 0.024879, -0.0033788, 0.0001518, 1.1713e-05, -1.1203e-06),
    11: (99.0, -0.13621, 0.12363, -0.076024, 0.032906, -0.0098271, 0.0019449, -0.00024229, 1.7175e-05, -5.2753e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8307, 0.9215, 1.55),  # 1
    (12.4942, 0.1, None),
    (0.0, 0.1, None),
    (3.966, 0.4, 1.67),
    (1.8515, 0.8823, None),  # 5
    (4.0124, 0.4, 1.55),
    (3.8144, 1.249, None),
    (-8.5387, 0.9167, 1.65),
    (-3.185, 0.1, None),
    (-2.5899, 0.4, 1.54),  # 10
    (-173.6083, 1.2126, None),  # 11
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
