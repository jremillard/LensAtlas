"""Miniature camera lens, 6 elements, 4.082 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.067446, -0.025801, 0.11639, -0.34744, 0.53919, -0.57785, 0.66328, -0.75645, 0.49471, -0.12153),
    2: (0.0, -0.013288, -0.24022, 0.24605, -0.44143, 0.18057, 0.16627, 0.50055, -0.039018, -0.39441),
    3: (0.0, -0.041819, -0.019524, 0.040703, -0.84345, 0.86344, 0.58064, -0.34056, -0.26464, 0.025636),
    4: (-1.2554, -0.10904, 0.19945, 0.12268, -1.1495, 1.2889, -0.34802, 0.052893, 0.04392, 0.018242),
    5: (0.0, -0.14172, -0.21137, 1.9613, -6.4015, 12.636, -16.845, 13.612, -4.5146, -0.063528),
    6: (0.0, -0.077401, 0.084939, 0.0069216, -0.015865, -0.052411, -0.002157, 0.094068, 0.094418, -0.098209),
    7: (0.0, -0.27992, 0.21646, 0.066296, -0.2385, 0.24388, -0.37196, 0.38315, -0.18486, 0.02647),
    8: (1.6137, -0.27725, 0.10199, 0.1613, -0.23463, 0.16446, -0.072274, 0.013353, -0.00059597, 0.00092044),
    9: (0.0, -0.014884, -0.079442, 0.045477, -0.0080075, 0.0018933, -0.0021607, 0.00064115, 9.3078e-05, -5.548e-05),
    10: (-2.1255, 0.039422, -0.0043959, -0.00058635, -5.7784e-05, -7.0784e-05, 4.3132e-05, -8.9719e-07, -3.2969e-06, -3.4815e-07),
    11: (-7.8575, -0.17284, 0.077362, -0.009227, -0.00095243, 0.00018042, 3.7556e-05, -1.0555e-05, 7.8146e-07, -2.8123e-09),
    12: (-5.9606, -0.12757, 0.065509, -0.025422, 0.0065577, -0.001094, 0.00011115, -6.3417e-06, 1.6023e-07, 2.2473e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.59, 0.919, 1.5439),  # 1
    (8.717, 0.025, None),
    (10.338, 0.23, 1.6713),
    (3.355, 0.062, None),
    (3.903, 0.252, 1.5439),  # 5
    (5.241, 0.213, None),
    (6.3, 0.213, 1.6713),
    (4.219, 0.205, None),
    (51.363, 0.561, 1.5439),
    (-1.977, 0.353, None),  # 10
    (-4.517, 0.77, 1.5352),
    (2.321, 0.325, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.5, None),  # 14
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
