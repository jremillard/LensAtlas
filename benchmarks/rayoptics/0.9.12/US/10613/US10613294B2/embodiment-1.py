"""Miniature camera lens, 6 elements, 4.149 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.58085, -0.006613691, 0.007615205, -0.012099143, 0.014402326, -0.010108995, 0.002943087, -0.000251992),
    2: (1.3664, -0.001170228, -0.002240348, 0.002389474, -0.000882456, -0.007375485, 0.007722114, -0.00454768),
    3: (-51.623, 0.011702661, -0.050505776, -0.002665559, 0.035316638, -0.064882471, 0.031784917, -0.003944929),
    4: (-21.48, -0.065467748, -0.036230764, -0.03350369, 0.055575933, -0.059273757, 0.026874681, -0.001262825),
    5: (-11284000000000.0, -0.077938732, -0.042472434, -0.044052023, -0.00432379, 0.022466932, 0.000751206, -0.002698119),
    6: (-44613000.0, -0.037834807, 0.053785748, -0.14010488, 0.14630473, -0.088050003, 0.020039873, 0.001996655),
    7: (4.429, -0.021313454, 0.027704776, 0.062841922, -0.058852298, -0.010390531, 0.023403554, -0.004221348),
    8: (-0.28144, 0.011442318, -0.035222004, 0.05377326, -0.037904352, 0.015822308, -0.002829882, 0.000305439),
    9: (-4.1784, -0.002234494, -0.18481285, 0.37005569, -0.4362125, 0.30337847, -0.11072783, 0.016039287),
    10: (-1.1821, -0.1614758, 0.24403475, -0.25558075, 0.17076962, -0.064002235, 0.0123, -0.000955),
    11: (-11.012, -0.1614758, 0.030919637, -0.001952991, -0.000261477, 9.49e-06, 6.65e-06, -5.78e-07),
    12: (-4.064, -0.11505466, 0.01654066, -0.00291448, 0.000302428, -1.68e-05, 4.58e-07, -7.81e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.844, 0.46, 1.6963),  # 1
    (2.905, 0.282, None),
    (4.721, 0.385, 1.514),
    (10.799, 0.205, None),
    (-1510.801, 0.292, 1.6659),  # 5
    (-1481.96, 0.2, None),
    (-3.108, 0.635, 1.7057),
    (-1.582, 0.077, None),
    (-1.447, 0.272, 1.7009),
    (-3.736, 0.266, None),  # 10
    (1.65, 1.003, 1.527),
    (1.64, 0.614, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.6, None),  # 14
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
