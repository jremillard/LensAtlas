"""Miniature camera lens, 7 elements, 4.127 mm, f/1.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.0808, 0.0096018, 0.0087118, -0.0071936, 0.0067098, 0.00089633, -0.0033065, 0.0013219),
    2: (-246.2933, -0.040742, 0.05326, -0.012375, -0.011658, 0.0022235, 0.0047801, -0.0012539),
    3: (-45.1227, -0.022368, 0.016258, 0.0091665, -0.015313, 0.0014712, 0.0090092, 0.0024777),
    4: (-7.1353, 0.0054319, 0.0057183, 0.0058423, 0.0087847, 0.00050192, 0.0027594, 0.00023494),
    5: (8.0977, 0.027442, -0.087237, 0.0065676, 0.024925, -0.010133, -0.027706, 0.015962),
    6: (26.4834, 0.0082492, -0.032561, 0.0051132, 0.00053554, 0.000161, 0.0010969, 0.00029649),
    7: (-110.1045, -0.064789, 0.0097375, 0.003161, 0.0013816, 0.0001775, 0.00030955, 0.00014011),
    8: (-223.6405, -0.083168, -0.014418, 0.0015771, 0.0013519, 0.00017872, 1.8069e-06, 2.5524e-05),
    9: (-0.4852, -0.049805, -0.036754, 0.0041135, 0.0068125, 0.0020462, 0.00033283, 0.00015336),
    10: (-2.3652, -0.04979, 0.0026143, 0.0015445, 0.0010235, 0.00052365, 5.8551e-06, 6.2666e-06),
    11: (-249.9932, -0.029609, 0.006395, 0.0008593, 0.0012615, 0.00014686, 5.1803e-06, 3.7413e-08),
    12: (-3.9735, 0.0043016, 0.0049512, 0.00011848, 8.8007e-06, 5.0527e-07, 5.8869e-08, 6.0667e-09),
    13: (13.79, -0.024283, 0.0038757, 5.9876e-06, 8.7103e-08, 2.6573e-08, 2.1848e-10, 6.7196e-10),
    14: (-7.6298, -0.031595, 0.0048554, 0.00054871, 6.7163e-06, 6.4093e-08, 1.7001e-08, 8.1162e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.999, 0.593, 1.5441),  # 1
    (6.159, 0.041, None),
    (3.591, 0.322, 1.8902),
    (2.927, 0.502, None),
    (-4.858, 0.211, 1.7427),  # 5
    (-8.582, 0.031, None),
    (5.956, 0.529, 1.5441),
    (40.395, 0.349, None),
    (-5.882, 0.762, 1.5352),
    (-1.258, 0.031, None),  # 10
    (48.543, 0.395, 1.5855),
    (6.466, 0.491, None),
    (-16.517, 0.346, 1.5352),
    (1.835, 0.5, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.267, None),  # 16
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
