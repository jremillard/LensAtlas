"""Miniature camera lens, 7 elements, 4.2 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-12.3169, 0.22261, -0.32755, 0.40141, -0.38468, 0.19609, 0.004996, -0.080708, 0.049884, -0.010373),
    2: (-20.2402, 0.00026218, -0.11789, 0.24437, -0.57925, 0.98217, -1.0389, 0.66604, -0.23552, 0.03512),
    3: (-16.8635, -0.038707, -0.016498, -0.07964, 0.24714, -0.21793, 0.065652, 0.031068, -0.032045, 0.008016),
    4: (-18.1535, -0.058394, 0.15273, -0.60227, 1.332, -1.7391, 1.3512, -0.5972, 0.1309, -0.0089617),
    5: (70.4206, -0.08688, 0.2727, -0.96314, 2.2204, -3.3611, 3.2253, -1.8653, 0.5956, -0.081332),
    6: (-24.0313, 0.080721, -0.098422, 0.16726, -0.2787, 0.30103, -0.13247, -0.051995, 0.089831, -0.029444),
    7: (-99.0, -0.052828, 0.0098315, -0.149, 0.75039, -1.8674, 2.6281, -2.1633, 0.97547, -0.18574),
    8: (-99.0, -0.085319, -0.0039493, -0.0021294, 0.23324, -0.64357, 0.81359, -0.55072, 0.19603, -0.02983),
    9: (-99.0, -0.085109, 0.0020862, 0.00085099, 0.23401, -0.64375, 0.8136, -0.55072, 0.19603, -0.02983),
    10: (-775.0295, -0.088702, 0.030144, -0.14192, 0.35765, -0.44402, 0.31184, -0.12225, 0.024345, -0.0018652),
    11: (-124.7966, 0.18519, -0.46717, 0.64843, -0.73105, 0.59194, -0.32166, 0.10927, -0.020658, 0.0016458),
    12: (-37.8396, 0.041308, -0.034013, -0.032519, 0.045445, -0.025459, 0.0080478, -0.0014705, 0.00014366, -5.7703e-06),
    13: (-2.657, -0.25245, 0.13735, -0.059682, 0.019844, -0.0042708, 0.0005295, -3.0892e-05, 1.3552e-07, 4.4158e-08),
    14: (-4.1622, -0.13255, 0.071056, -0.031808, 0.010282, -0.0023232, 0.00036407, -3.8023e-05, 2.3686e-06, -6.5792e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8275, 0.4502, 1.54),  # 1
    (3.5328, 0.1855, None),
    (4.2279, 0.4309, 1.54),
    (-6.9708, 0.03, None),
    (10.8664, 0.258, 1.66),  # 5
    (2.7719, 0.3626, None),
    (-24.6688, 0.25, 1.64),
    (-6.2128, 0.0904, None),
    (-5.0274, 0.3163, 1.64),
    (-9.0025, 0.2645, None),  # 10
    (4.9575, 0.5252, 1.64),
    (6.0503, 0.3045, None),
    (2.1645, 0.582, 1.54),
    (1.3857, 0.27, None),
    (0.0, 0.3, 1.52),  # 15
    (0.0, 0.5491, None),  # 16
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
