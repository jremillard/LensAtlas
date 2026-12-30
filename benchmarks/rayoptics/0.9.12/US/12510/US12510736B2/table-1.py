"""Miniature camera lens, 8 elements, 6.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.00082, -0.0491, 0.234, -0.475, -0.182, 3.36, -8.9, 13.3, -13.1, 8.93),
    2: (-7.38, 0.166, -1.92, 10.5, -36.0, 84.6, -141.0, 170.0, -150.0, 96.9),
    3: (2.12, 0.0377, -0.757, 4.23, -13.9, 31.1, -49.1, 56.1, -46.8, 28.3),
    4: (1.04, 0.171, -1.89, 12.4, -51.8, 149.0, -305.0, 455.0, -499.0, 403.0),
    5: (-1.0, 0.231, -3.03, 19.9, -83.7, 240.0, -487.0, 712.0, -760.0, 591.0),
    6: (-47.4, -0.185, 1.86, -11.0, 41.0, -104.0, 185.0, -239.0, 224.0, -153.0),
    7: (-3.72, 0.0379, -0.485, 1.97, -5.14, 9.07, -11.3, 10.1, -6.55, 3.08),
    8: (-7.08, 0.0324, -0.122, 0.101, 0.12, -0.414, 0.524, -0.4, 0.204, -0.0717),
    9: (3.04, 0.0871, -0.159, 0.00542, 0.453, -0.884, 0.919, -0.61, 0.271, -0.0809),
    10: (-6.51, 0.057, -0.182, 0.395, -0.775, 1.21, -1.39, 1.16, -0.698, 0.304),
    11: (-2.77, -0.0513, 0.0591, -0.126, 0.178, -0.168, 0.107, -0.0452, 0.0114, -0.000885),
    12: (-1.0, -0.0709, 0.0532, -0.0477, 0.0323, -0.0147, 0.00407, -0.000431, -0.000127, 6.43e-05),
    13: (-0.65, -0.0364, -0.00722, 0.023, -0.0251, 0.0155, -0.00623, 0.00171, -0.000329, 4.46e-05),
    14: (-2.43, -0.00295, -0.0201, 0.0273, -0.0227, 0.0118, -0.0041, 0.000994, -0.000172, 2.13e-05),
    15: (2.31, -0.0817, 0.0404, -0.014, 0.00346, -0.000597, 7.47e-05, -7.12e-06, 5.43e-07, -3.37e-08),
    16: (-1.0, -0.0911, 0.0422, -0.0153, 0.00398, -0.000747, 0.000102, -1.03e-05, 7.64e-07, -4.2e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0523, 0.776, 1.546),  # 1
    (5.8717, 0.047, None),
    (6.5539, 0.26, 1.679),
    (4.0199, 0.337, None),
    (6.0343, 0.3, 1.667),  # 5
    (4.7699, 0.201, None),
    (9.8754, 0.36, 1.546),
    (11744.584, 0.104, None),
    (-7.0192, 0.3, 1.57),
    (-8.5085, 0.317, None),  # 10
    (7.9018, 0.4, 1.644),
    (6.4613, 0.606, None),
    (4.4622, 0.552, 1.546),
    (23.2642, 1.041, None),
    (-8.3725, 0.5, 1.537),  # 15
    (3.7756, 0.1, None),
    (0.0, 0.11, 1.518),
    (0.0, 0.665, None),  # 18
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
