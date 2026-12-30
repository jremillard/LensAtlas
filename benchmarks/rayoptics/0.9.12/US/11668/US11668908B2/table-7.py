"""Miniature camera lens, 6 elements, 5.39 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.4675, 0.036597, 0.001372, -0.00625, 0.011799, -0.01232, 0.008171, -0.0034, 0.000809, -8.7e-05),
    2: (-5.8425, -0.04502, 0.060343, -0.05622, 0.043536, -0.02835, 0.014877, -0.0059, 0.001543, -0.00019),
    3: (-18.8001, -0.04309, 0.06009, -0.0512, 0.03969, -0.0263, 0.014787, -0.00627, 0.001749, -0.00023),
    4: (-6.1956, 0.005499, 0.016481, 1.52e-05, -0.04272, 0.12868, -0.19141, 0.16152, -0.07295, 0.013903),
    5: (-89.8558, -0.04294, -0.03926, 0.15235, -0.45562, 0.81735, -0.91536, 0.62281, -0.23566, 0.038254),
    6: (-27.6991, -0.09018, 0.040131, -0.03417, 0.016911, -0.00324, -0.0136, 0.01651, -0.00727, 0.001179),
    7: (-99.0, -0.13196, 0.070207, -0.04015, 0.039166, -0.04375, 0.024079, -0.00577, 0.000555, -3.8e-05),
    8: (-76.6922, -0.10026, 0.040889, -0.01401, 0.01251, -0.01461, 0.008833, -0.00287, 0.000523, -4.3e-05),
    9: (-88.4504, -0.02521, -0.01954, 0.01742, -0.01312, 0.007871, -0.00318, 0.00076, -9.5e-05, 4.79e-06),
    10: (-4.2639, -0.0015, -0.01631, 0.007288, -0.00219, 0.000733, -0.00018, 2.51e-05, -1.7e-06, 4.54e-08),
    11: (0.0727, -0.08232, 0.026057, -0.00292, 6.96e-05, 1.26e-05, -8e-07, -3e-08, 4.02e-09, -1e-10),
    12: (-15.8915, -0.04346, 0.012281, -0.0025, 0.000405, -5.3e-05, 5.02e-06, -3.1e-07, 1.08e-08, -1.6e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0488, 0.9026, 1.55),  # 1
    (11.0822, 0.04, None),
    (8.845, 0.4334, 1.68),
    (4.1385, 0.4788, None),
    (-18.7761, 0.3931, 1.55),  # 5
    (-23.8521, 0.1518, None),
    (2663.528, 0.35, 1.67),
    (72.2376, 0.5502, None),
    (15.5731, 0.692, 1.55),
    (-3.8828, 0.96, None),  # 10
    (-4.7813, 0.4879, 1.54),
    (3.1843, 0.4663, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.1338, None),  # 14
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
