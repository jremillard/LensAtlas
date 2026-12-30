"""Miniature camera lens, 9 elements, 6.06 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.2199, -0.0006594, -0.0005236, 0.000607, -0.0005818, 0.0001912, -1.569e-05, -8.512e-06),
    2: (0.0, -0.01764, 0.02219, -0.01439, 0.004917, -0.0007478, -3.74e-05, -1.655e-05),
    3: (-16.76, -0.0228, 0.02374, -0.01333, 0.004912, -0.00097, 0.000171, -1.74e-05),
    4: (-12.16, 0.02219, -0.01436, 0.01134, -0.00546, 0.002152, -0.0003931, 0.0001093),
    5: (0.0, -0.006314, -0.002763, 0.000624, 0.000414, 0.0001266, 9.873e-05, -3.07e-05),
    6: (0.0, -0.00548, 0.0005762, 0.0008163, 0.0004009, 0.0001928, 4.389e-05, -3.359e-05),
    7: (0.0, -0.02064, -0.01059, 0.0004035, -0.0002178, 0.0003446, 0.0001113, -2.203e-05),
    8: (0.0, -0.009944, -0.01153, -0.001029, 0.0003535, 0.0002212, 8.862e-05, -7.387e-05),
    9: (0.0, -0.01647, -0.002572, 0.001548, 8.802e-05, 4.459e-05, -3.966e-06, -2.965e-05),
    10: (0.0, -0.04498, -0.0002952, 0.001303, 0.0004486, 3.926e-05, -4.778e-06, -1.07e-06),
    11: (0.0, -0.04431, -0.0008291, -0.002111, 7.704e-05, 0.0003107, 3.334e-05, -1.973e-05),
    12: (0.0, -0.05006, 0.01098, -0.002395, -0.00132, 0.001132, -0.0002659, 2.17e-05),
    13: (0.6969, -0.01122, 0.021, -0.01214, 0.004163, -0.0006811, 2.917e-05, 2.409e-06),
    14: (-2.539, -0.01543, 0.01586, -0.008556, 0.002352, -0.0003046, 1.704e-05, -4.367e-07),
    15: (0.0, -0.02121, -0.000522, -0.001062, 0.000302, -5.896e-05, 5.53e-06, -2.842e-07),
    16: (0.0, -0.01646, -0.0001196, -0.0005224, 0.0001097, -8.36e-06, -3.357e-08, 2.621e-08),
    17: (0.0, -0.07153, 0.01515, -0.001782, 0.000145, -8.44e-06, 3.144e-07, -6.499e-09),
    18: (-3.15, -0.04781, 0.01153, -0.00208, 0.0002372, -1.594e-05, 5.787e-07, -8.732e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.47, 0.888, 1.5443),  # 1
    (28.322, 0.05, None),
    (5.609, 0.277, 1.6707),
    (3.323, 0.205, None),
    (4.472, 0.26, 1.6707),  # 5
    (4.097, 0.434, None),
    (34.457, 0.318, 1.5443),
    (21.059, 0.078, None),
    (105.646, 0.441, 1.5443),
    (35.962, 0.246, None),  # 10
    (21.491, 0.464, 1.5443),
    (-7.238, 0.165, None),
    (-3.133, 0.255, 1.6707),
    (-3.093, 0.115, None),
    (5.374, 0.39, 1.5443),  # 15
    (4.755, 0.437, None),
    (8.773, 1.182, 1.5443),
    (2.665, 0.25, None),
    (0.0, 0.21, 1.5163),
    (0.0, 0.682, None),  # 20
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
