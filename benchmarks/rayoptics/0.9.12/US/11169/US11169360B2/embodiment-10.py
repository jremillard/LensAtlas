"""Miniature camera lens, 7 elements, 4.02 mm, f/1.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.4796, -0.0094343, -0.0083426, 0.00079909, -0.004647, 0.00173, -9.9183e-05, 0.0, 0.0, 0.0),
    2: (-0.4295, -0.0034308, -8.6372e-05, -0.00030731, -4.3545e-06, 1.4284e-06, -2.4917e-05, -3.153e-05, -9.6032e-06, 1.8009e-05),
    3: (-0.2916, -0.0021187, 0.00070835, 0.00077288, 0.00042184, 0.00022715, 0.00012196, 4.8125e-05, -3.1134e-06, -3.58e-05),
    4: (0.1778, -0.0074202, 0.014945, -0.033317, 0.01499, 0.0058679, -0.0033193, 0.00074391, -5.3378e-09, 8.3653e-10),
    5: (0.5491, 0.014058, 0.017971, 0.0039204, 0.002045, -0.00041654, 0.00085506, -4.9389e-09, -1.8118e-09, 1.612e-09),
    6: (99.0, -0.093315, 0.089463, 0.05778, -0.25936, 0.26509, -0.097705, -1.0544e-07, 4.1208e-08, -2.972e-09),
    7: (-21.5746, 0.048002, -0.095372, 0.25522, -0.34746, 0.2628, -0.11816, 2.189e-08, 8.1709e-09, -1.0764e-08),
    8: (-3.5752, -0.024574, 0.018342, 0.035592, -0.015638, -0.010391, -0.0085217, -2.9796e-08, 2.7091e-08, -8.5979e-09),
    9: (3.2894, -0.015102, -0.028843, -0.019253, 0.012871, -0.01914, -0.00053075, -8.7903e-08, 2.2028e-08, 4.0324e-10),
    10: (0.0, 0.011988, -0.024404, 0.0048175, -0.0060862, -0.0051195, 0.0045977, 0.0, 0.0, 0.0),
    11: (5.9765, 0.017364, -0.046444, -0.033318, 0.047742, -0.014978, 0.0044948, 0.0, 0.0, 0.0),
    12: (1.119, 0.08323, -0.057597, 0.0055168, 0.0052438, 0.0024811, -0.0011309, 0.0, 0.0, 0.0),
    13: (-1.5265, -0.022738, 0.0087573, -0.00018348, -0.00010384, 4.0418e-07, 2.6489e-07, 0.0, 0.0, 0.0),
    14: (-99.0, -0.047762, 0.0097745, -0.0010579, -0.00011449, 2.2579e-05, -1.4244e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7758, 0.4474, 1.55),  # 1
    (2.851, 0.05, None),
    (2.8517, 0.25, 1.67),
    (1.6616, 0.096, None),
    (1.9013, 0.6595, 1.55),  # 5
    (12.7848, 0.1353, None),
    (2.5846, 0.2812, 1.67),
    (2.7044, 0.2563, None),
    (8.4588, 0.2896, 1.54),
    (-49.4589, 0.4226, None),  # 10
    (-3.3465, 0.3509, 1.64),
    (-2.4157, 0.5138, None),
    (-3.1355, 0.25, 1.54),
    (5.1298, 0.6973, None),
    (-18.4604, -0.019525, None),  # 15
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
