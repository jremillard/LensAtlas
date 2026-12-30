"""Miniature camera lens, 7 elements, 4.10 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.0, -0.028468, 0.0035684, 0.060853, -0.063738, 0.031313, -0.0061435, 0.0, 0.0),
    2: (0.0, -0.081688, -0.17221, 0.42211, -0.3844, 0.18212, -0.036471, 0.0, 0.0),
    3: (0.0, 0.028426, -0.08656, 0.033925, -0.010734, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 0.29931, -0.2135, -0.20647, 0.33713, -0.16978, 0.030656, 0.0, 0.0),
    5: (-9.4548, 0.15724, -0.27821, -0.1257, 0.44984, -0.29927, 0.066242, 0.0, 0.0),
    6: (-3.2621, -0.16574, 0.47694, -1.3467, 1.6963, -1.0115, 0.23716, 0.0, 0.0),
    7: (5.2523, 0.058777, 0.087109, -0.16708, 0.056812, 0.11122, -0.084023, 0.0, 0.0),
    8: (-99.0, 0.052887, -0.011217, 0.28052, -0.36792, 0.27034, -0.14415, 0.0, 0.0),
    9: (2.2064, 0.030614, 0.12755, -0.0021641, -0.09869, 0.040577, 0.009029, 0.0, 0.0),
    10: (2.0922, -0.28894, 1.0718, -1.6771, 1.6979, -1.004, 0.25724, 0.0, 0.0),
    11: (22.4692, -0.44732, 1.2425, -2.0163, 2.0034, -0.93377, -0.031742, 0.19626, -0.051912),
    12: (0.5089, -0.071463, 0.0573, -0.032432, 0.058307, -0.096518, 0.091924, -0.039509, 0.0060555),
    13: (-4.8627, -0.30024, 0.15989, -0.062567, 0.018216, -0.0034001, 0.00036662, -1.984e-05, 3.6744e-07),
    14: (-5.082, -0.13474, 0.064286, -0.022667, 0.0051432, -0.00071166, 5.2592e-05, -1.237e-06, -3.5609e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.841, 0.218, 1.54),  # 1
    (2.3566, 0.01, None),
    (1.965, 0.3744, 1.55),
    (685.1079, 0.01, None),
    (1.5263, 0.21, 1.67),  # 5
    (1.1441, 0.0978, None),
    (3.0001, 0.3513, 1.54),
    (297.7254, 0.4684, None),
    (-1.893, 0.25, 1.67),
    (-2.533, 0.0324, None),  # 10
    (-5.5623, 0.6322, 1.55),
    (-2.2248, 1.0213, None),
    (2.4585, 0.459, 1.54),
    (1.2411, 0.4499, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.4053, None),  # 16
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
