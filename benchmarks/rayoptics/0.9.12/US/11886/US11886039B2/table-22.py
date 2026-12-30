"""Miniature camera lens, 6 elements, 3.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.3658, 0.007829, 0.084816, -0.09269, -1.4469, 8.0323, -19.227, 23.898, -14.924, 3.5826),
    2: (3.0431, -0.16533, -0.4507, 7.5843, -45.653, 165.77, -378.18, 524.84, -402.92, 130.62),
    3: (0.0, -0.17915, -0.45229, 9.3457, -55.659, 198.93, -448.64, 619.46, -474.75, 153.69),
    4: (-6.7712, -0.07939, 1.6338, -16.935, 122.83, -547.86, 1503.5, -2480.1, 2258.2, -871.19),
    5: (99.0, -0.13998, 1.078, -11.103, 70.447, -293.78, 778.73, -1259.7, 1127.1, -423.28),
    6: (-99.0, -0.26778, 0.90207, -4.4571, 19.474, -67.103, 151.87, -209.88, 159.74, -50.485),
    7: (0.0, -0.56833, 1.2719, -3.9955, 11.918, -29.046, 50.653, -57.956, 38.975, -11.58),
    8: (0.0, -0.4627, 0.95439, -2.9009, 7.4222, -13.15, 15.149, -10.472, 3.8832, -0.59039),
    9: (13.9425, -0.02629, -0.36431, 1.1815, -2.1546, 2.3128, -1.5725, 0.66222, -0.15496, 0.015219),
    10: (-16.2257, 0.021789, -0.29603, 0.81718, -1.0528, 0.74205, -0.30692, 0.074532, -0.00985, 0.000547),
    11: (0.2314, -0.51436, 0.53326, -0.27623, 0.090082, -0.01974, 0.002951, -0.00029, 1.75e-05, -4.8e-07),
    12: (-17.704, -0.27378, 0.25383, -0.14913, 0.056712, -0.01398, 0.002175, -0.0002, 1.03e-05, -2.2e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3129, 0.4943, 1.55),  # 1
    (4.7619, 0.0479, None),
    (5.1694, 0.21, 1.68),
    (2.7513, 0.2232, None),
    (33.3333, 0.2608, 1.55),  # 5
    (112.4315, 0.112, None),
    (7.1429, 0.2268, 1.68),
    (6.8317, 0.4477, None),
    (6.1211, 0.4211, 1.55),
    (-3.2655, 0.6079, None),  # 10
    (-4.0633, 0.315, 1.55),
    (1.8642, 0.3454, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.1776, None),  # 14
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
