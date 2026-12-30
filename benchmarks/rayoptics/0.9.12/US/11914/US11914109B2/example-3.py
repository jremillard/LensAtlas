"""Miniature camera lens, 6 elements, 5.89 mm, f/1.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    2: (-0.1218, 0.0047392, -0.020264, 0.071946, -0.15248, 0.20618, -0.18828, 0.12013, -0.05454, 0.017711, -0.0040813, 0.00065128, -6.8386e-05, 4.2479e-06, -1.182e-07),
    3: (0.0059, -0.15069, 0.41137, -0.94954, 1.5194, -1.7016, 1.3623, -0.79194, 0.33675, -0.10456, 0.023411, -0.0036765, 0.00038389, -2.3921e-05, 6.727e-07),
    4: (-0.9676, -0.1346, 0.39436, -0.8755, 1.2923, -1.255, 0.77707, -0.2637, 0.0018902, 0.04559, -0.023918, 0.0065697, -0.001065, 9.6457e-05, -3.7791e-06),
    5: (-79.0987, 0.021649, 0.13186, -0.70282, 1.8039, -2.971, 3.3288, -2.6007, 1.438, -0.56647, 0.15837, -0.030838, 0.0040007, -0.00031301, 1.1253e-05),
    6: (-2.9214, 0.021179, 0.37251, -1.5268, 3.9173, -6.9609, 8.7965, -8.0533, 5.4069, -2.6696, 0.9597, -0.24445, 0.041773, -0.0042888, 0.00019961),
    7: (0.5477, -0.11845, 0.58554, -1.9223, 5.2467, -11.07, 17.716, -21.661, 20.38, -14.716, 8.0167, -3.1805, 0.86364, -0.14287, 0.010811),
    8: (0.0216, -0.17083, -0.18453, 2.8961, -16.78, 60.811, -150.81, 265.29, -336.43, 308.47, -202.51, 92.747, -28.127, 5.0729, -0.41174),
    9: (0.7826, -0.092219, 0.29669, -3.0785, 20.286, -87.494, 258.08, -535.52, 794.09, -844.92, 639.72, -336.27, 116.6, -23.973, 2.2131),
    10: (59.7816, -0.056677, 0.07766, -0.20802, 0.48533, -0.98687, 1.5423, -1.7686, 1.4705, -0.8811, 0.37544, -0.11064, 0.021381, -0.0024327, 0.00012338),
    11: (73.8854, -0.16406, 0.33994, -0.79951, 1.5383, -2.275, 2.5059, -2.0417, 1.2277, -0.54176, 0.17296, -0.038839, 0.0058169, -0.00052199, 2.1262e-05),
    12: (-15.9353, -0.26276, 0.023122, 0.46985, -1.1548, 1.6762, -1.6795, 1.2083, -0.63204, 0.24012, -0.065414, 0.012427, -0.0015609, 0.0001164, -3.8999e-06),
    13: (-6.1251, -0.25923, 0.16888, 0.023591, -0.27161, 0.42828, -0.40635, 0.26578, -0.12463, 0.042313, -0.010323, 0.0017648, -0.00020068, 1.3632e-05, -4.1846e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.0631, None),  # 1
    (2.6945, 0.8632, 1.55),
    (2.9099, 0.02, None),
    (1.784, 1.1576, 1.55),
    (13.7669, 0.0705, None),  # 5
    (-10.0645, 0.24, 1.67),
    (2.9924, 0.2394, None),
    (1.6798, 0.2675, 1.67),
    (2.1142, 1.1622, None),
    (39.446, 0.5199, 1.67),  # 10
    (108.1847, 0.3723, None),
    (2.205, 0.3, 1.55),
    (1.7057, 0.184, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.6434, None),  # 15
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
