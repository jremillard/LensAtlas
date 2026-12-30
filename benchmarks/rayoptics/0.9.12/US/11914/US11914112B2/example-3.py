"""Miniature camera lens, 6 elements, 4.75 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (-0.9434789, -0.01061367, 0.03034698, -0.104924, 0.1567821, -0.1388508, 0.0692151, -0.01777868, 0.001833891),
    3: (-19.33237, 0.006440275, -0.08213866, 0.07033553, -0.02388811, -0.006218423, 0.01071256, -0.004034217, 0.0004930967),
    4: (-12.62369, 0.01478432, -0.08668202, 0.1256776, -0.1248753, 0.1080923, -0.05952147, 0.0174447, -0.002133891),
    5: (0.0, -0.04969667, -0.003401601, 0.1565348, -0.3143928, 0.2881146, -0.140113, 0.0354317, -0.003718537),
    6: (0.0, -0.04509565, 0.06456708, 0.08334343, -0.292364, 0.293385, -0.139531, 0.03236286, -0.002884823),
    7: (0.2241514, -0.03000095, 0.1479593, -0.2879932, 0.4403529, -0.4930071, 0.3545269, -0.1407356, 0.0236403),
    8: (0.8952513, -0.09933715, 0.08788337, -0.2094179, 0.3020337, -0.2447, 0.1017899, -0.01692173, 0.0),
    9: (-0.1014138, -0.08893441, 0.0716185, -0.1651191, 0.1956632, -0.1262305, 0.0419746, -0.005479198, 0.0),
    10: (3.394563, -0.02024279, 0.1137753, -0.1671283, 0.09188784, -0.02308781, 0.001655025, 0.0001849862, 0.0),
    11: (-6.078759, 0.01627193, 0.1144877, -0.2196053, 0.1487496, -0.04960324, 0.008276478, -0.0005542113, 0.0),
    12: (0.0, 0.07145853, -0.0450134, -0.05846686, 0.05679771, -0.02020163, 0.003347438, -0.0002148888, 0.0),
    13: (0.0, 0.06432511, -0.08124917, 0.02954763, -0.00536188, 0.000498383, -1.883239e-05, 0.0, 0.0),
    14: (4.150653, -0.1448534, 0.03544736, -0.001399683, -0.0006460925, 0.0001132658, -7.460089e-06, 1.788885e-07, 0.0),
    15: (-8.353354, -0.08162864, 0.02746317, -0.006541535, 0.001113813, -0.0001310477, 8.967279e-06, -2.557794e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.3728, None),  # 1
    (2.0695, 0.5133, 1.544),
    (3.3852, 0.1434, None),
    (3.076, 0.6514, 1.544),
    (-71.5347, 0.0324, None),  # 5
    (241.8758, 0.22, 1.661),
    (4.5, 0.4268, None),
    (5.6055, 0.3116, 1.661),
    (7.555, 0.4923, None),
    (-8.6513, 0.4232, 1.535),  # 10
    (-2.6257, 0.0316, None),
    (0.0, 0.45, 1.661),
    (0.0, 0.3232, None),
    (15.3104, 0.5, 1.535),
    (1.8126, 0.3, None),  # 15
    (0.0, 0.21, 1.517),
    (0.0, 0.576, None),  # 17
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
