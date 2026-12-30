"""Miniature camera lens, 6 elements, 4.301 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.15432, 0.015244, -0.011387, -0.0055614, 0.014746, -0.0043749, 0.0047676, -0.0070559),
    2: (16.22, -0.14675, 0.11277, -0.026633, -0.027661, 0.014471, 0.0083258, -0.0089315),
    3: (20.68, -0.15764, 0.15996, -0.062303, -0.02333, 0.010337, 0.011435, -0.0050005),
    4: (5.0717, -0.055631, 0.086672, -0.028937, 0.0088437, -0.041567, 0.04037, -0.010302),
    5: (0.0, -0.059835, 0.0023258, 0.0029225, -0.009818, 0.023912, -0.0297, 0.014949),
    6: (1.6706, -0.07337, -0.011485, 0.0042432, 0.0016093, -0.014503, 0.0090981, -0.001535),
    7: (-47.239, -0.12439, 0.070279, -0.014153, -0.00013191, 0.0025026, -0.0012808, 0.00015336),
    8: (-3.7032, -0.1217, 0.060951, -0.00080399, -0.0021075, -0.00033381, 0.0001092, -3.9575e-07),
    9: (-0.9723, -0.059848, -0.00079148, -0.00057678, -0.00096111, 0.00058316, -0.00018931, 2.4784e-05),
    10: (-5821.8, 0.032812, -0.031952, 0.0090081, -0.0015467, 0.00017887, -1.5759e-05, 8.7104e-07),
    11: (-1.6822, 0.021973, -0.015697, 0.0058206, -0.00098915, 8.9945e-05, -4.1752e-06, 9.1514e-08),
    12: (-222.47, 0.005279, -0.0083869, 0.0026431, -0.00051203, 5.2733e-05, -2.656e-06, 5.9027e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.883, 0.668, 1.5439),  # 1
    (5.857, 0.056, None),
    (6.136, 0.243, 1.902),
    (3.572, 0.312, None),
    (-32.846, 0.493, 1.5439),  # 5
    (-3.744, 0.335, None),
    (-5.635, 0.16, 1.6355),
    (-6.99, 0.358, None),
    (2.977, 0.43, 1.5352),
    (-43.637, 0.79, None),  # 10
    (-1.323, 0.2, 1.5352),
    (-8.3, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.45, None),  # 14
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
