"""Miniature camera lens, 6 elements, 6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0183, -0.0026936, -0.0023954, 0.0040224, -0.0094496, 0.011348, -0.0083336, 0.0035644, -0.00081985, 7.5408e-05),
    2: (278.8809, 0.0077482, 0.0012074, -0.0029042, 0.002084, 0.0015562, -0.0041984, 0.0031102, -0.0010507, 0.00013749),
    3: (-0.0605, -0.011174, 0.023626, -0.011877, 0.009709, -0.0039011, -0.0034548, 0.0048783, -0.0022291, 0.00037507),
    4: (0.0749, -0.01224, 0.030848, 0.0038127, -0.031131, 0.077315, -0.10286, 0.078985, -0.03288, 0.0057277),
    5: (-4.7999, 0.010511, 0.0053519, 0.025891, -0.050116, 0.080945, -0.082017, 0.051853, -0.01863, 0.0029499),
    6: (0.19955, -0.034596, -0.0080051, 0.050405, -0.12309, 0.19941, -0.20558, 0.13031, -0.046219, 0.0069149),
    7: (-1.6881, -0.1115, -0.071728, 0.12263, -0.26602, 0.37912, -0.38399, 0.26514, -0.11448, 0.023079),
    8: (-16.5263, -0.09123, -0.049215, 0.091533, -0.14529, 0.15667, -0.1055, 0.044351, -0.011269, 0.0015488),
    9: (-114.2302, -0.23775, 0.15285, -0.4379, 1.0141, -1.5756, 1.6197, -1.1032, 0.49739, -0.14662),
    10: (-1.2994, -0.29771, 0.34497, -0.56776, 0.82513, -0.87821, 0.65879, -0.34744, 0.12898, -0.033488),
    11: (-29.4034, -0.10835, 0.13928, -0.19957, 0.2179, -0.16149, 0.077282, -0.023281, 0.0042117, -0.00041169),
    12: (0.0, -0.098974, 0.075349, -0.071286, 0.053318, -0.026733, 0.0084467, -0.0016144, 0.0001702, -7.608e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8963, 0.8269, 1.55),  # 1
    (60.0, 0.1086, None),
    (6.0202, 0.2715, 1.68),
    (2.6088, 0.6363, None),
    (3.3524, 0.4454, 1.54),  # 5
    (4.2195, 0.5171, None),
    (7.0494, 0.2615, 1.67),
    (5.5665, 0.5404, None),
    (6.7316, 0.3297, 1.54),
    (1.9609, 0.3346, None),  # 10
    (9.8587, 0.6852, 1.68),
    (62.1095, 0.1535, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5415, None),  # 14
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
