"""Miniature camera lens, 7 elements, 3.884 mm, f/2.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.011, -0.034846, 0.0061118, -0.0063851, -0.049377, 0.048331, -0.01821, -0.0040592),
    2: (-2.4384, 0.013157, -0.054838, 0.0097285, -0.00082531, -0.03315, 0.0008904, 0.0059411),
    3: (-1.267, -0.038009, 0.0096767, 0.04112, -0.012914, 0.0087195, 0.0030925, -0.0031778),
    4: (-56.457, -0.071999, 0.044607, 0.0035786, 0.064874, -0.010487, 0.0043088, 0.0082435),
    5: (-14.177, -0.068609, -0.019332, 0.060968, 0.0022513, -0.0064341, -0.0033531, -0.0024898),
    6: (-209.23, -0.069992, -0.033926, 0.0033659, 0.017457, 0.0064381, -0.010979, 0.0025308),
    7: (9.1671, -0.10694, -0.020808, 0.0031826, -0.0051504, 0.0020112, 0.0065453, 0.00093255),
    8: (10.957, -0.079089, 0.028167, -0.011953, 0.0023005, 6.2049e-05, -0.00053304, 0.00022983),
    9: (1.6442, 0.0040244, 0.020963, -0.0056175, -0.0002651, -0.00028391, 2.3946e-05, 2.8978e-05),
    10: (-5.1269, -0.054797, 0.035895, -0.0045087, -0.00047181, 2.3938e-05, 1.6452e-05, 5.7112e-06),
    11: (0.0, -0.028163, 0.0012776, 0.00033348, 1.7901e-05, -7.2135e-06, -1.9323e-07, 7.8138e-08),
    12: (-4.4057, -0.01527, -0.0023201, 0.00058654, -8.2371e-05, -6.9729e-07, 4.0602e-07, 8.4583e-08),
    13: (-5.1648, -0.039461, 0.0034321, -0.00024467, 2.7461e-05, 4.7302e-06, -8.4506e-07, -2.0212e-09),
    14: (-4.442, -0.037972, 0.0039227, 4.5887e-05, -8.2628e-06, -3.2985e-06, 4.6085e-07, -2.8198e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.272, 0.21, 1.6613),  # 1
    (1.02, 0.127, None),
    (1.656, 0.526, 1.5352),
    (8.203, 0.19, None),
    (4.152, 0.403, 1.5352),  # 5
    (11.745, 0.388, None),
    (-4.651, 0.618, 1.6509),
    (-13.508, 0.343, None),
    (-3.796, 0.63, 1.7725),
    (-1.286, 0.03, None),  # 10
    (5.838, 0.37, 1.713),
    (3.158, 0.05, None),
    (1.882, 0.27, 1.6509),
    (0.926, 0.666, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.5, None),  # 16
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
