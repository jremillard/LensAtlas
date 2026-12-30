"""Wide-angle lens, 5 elements, 3.24 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-0.4403, -0.036116, 0.32936, -4.7278, 34.777, -158.91, 450.79, -775.89, 741.75, -302.33, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-99.0, -0.17667, 0.35756, -2.2528, 10.313, -35.179, 78.77, -106.9, 79.876, -25.647, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (80.0, -0.096149, 0.70408, -3.2129, 15.032, -54.956, 132.01, -190.47, 150.6, -50.678, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (7.2831, -0.038944, 0.56818, -1.7173, 6.0462, -20.177, 47.778, -70.173, 58.292, -21.032, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-15.3054, -0.40087, 3.4341, -49.537, 483.14, -3228.4, 15211.0, -51545.0, 126840.0, -226610.0, 290530.0, -260110.0, 154140.0, -54209.0, 8542.3),
    7: (-99.0, -0.14631, -0.67413, 10.624, -93.961, 523.73, -1979.1, 5271.5, -10091.0, 13955.0, -13825.0, 9571.1, -4397.3, 1204.8, -148.99),
    8: (6.3905, -0.031691, -0.041728, -1.1729, 9.9162, -43.92, 130.0, -262.65, 373.12, -376.66, 268.52, -131.95, 42.465, -8.0489, 0.68064),
    9: (-1.0591, 0.20147, -0.99627, 4.6499, -16.269, 39.158, -65.185, 76.295, -63.323, 37.294, -15.446, 4.3922, -0.81586, 0.089112, -0.004339),
    10: (44.7338, -0.12557, -0.21015, 0.37544, -0.27407, 0.11432, -0.028169, 0.0046975, -0.0014798, 0.00077121, -0.0002597, 5.1794e-05, -6.1285e-06, 4.0134e-07, -1.1266e-08),
    11: (-0.9586, -0.35906, 0.18825, -0.052094, -0.0091482, 0.013508, -0.0035474, -0.00097875, 0.0010048, -0.00035216, 7.1828e-05, -9.2427e-06, 7.4187e-07, -3.404e-08, 6.8343e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.681, 0.5512, 1.55),  # 1
    (-38.0173, 0.0904, None),
    (-63.0847, 0.21, 1.68),
    (4.612, 0.1604, None),
    (0.0, 0.111, None),  # 5
    (6.6667, 0.3607, 1.55),
    (5.6464, 0.2848, None),
    (-6.8192, 0.6951, 1.55),
    (-1.1253, 0.3825, None),
    (16.4792, 0.4435, 1.54),  # 10
    (1.1233, 0.3375, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.464, None),  # 13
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
