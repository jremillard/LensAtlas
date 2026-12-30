"""Miniature camera lens, 6 elements, 5.931 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.2494, -0.018097, 0.078739, -0.15042, 0.15691, -0.067694, 0.0, 0.0),
    2: (-88.264, 0.1695, 0.071974, -0.41368, 0.23389, -0.020687, 0.0, 0.0),
    3: (-42.765, 0.48556, -0.35482, -0.18147, 0.1518, 0.042057, 0.0, 0.0),
    4: (-34.625, 1.1517, -1.4835, 0.30738, 0.90538, -0.65108, 0.0, 0.0),
    5: (-87.694, 1.1529, -2.2693, 2.1812, -0.70412, -0.30799, 0.0, 0.0),
    6: (5.3386, 0.044052, -0.28707, -0.6668, 1.8024, -1.3865, 0.0, 0.0),
    7: (-90.433, 0.012921, -1.5066, 2.4486, -1.8632, 0.48356, 0.0, 0.0),
    8: (-16.473, -0.042428, -0.45035, 0.79805, -0.38557, 0.037162, 0.0, 0.0),
    9: (8.6758, -0.0017321, 0.085594, -0.053772, 0.014123, -0.0013347, 0.0, 0.0),
    10: (-62.279, -0.12316, 0.1627, -0.076943, 0.016961, -0.0014545, 0.0, 0.0),
    11: (-52.355, -0.21616, 0.17188, -0.095549, 0.033091, -0.0063803, 0.0006393, -2.6928e-05),
    12: (-2986500000000000.0, -0.1098, 0.038948, -0.0034959, -0.0062131, 0.0029711, -0.00055273, 3.8479e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.406, 0.831, 1.545),  # 1
    (-4.713, 0.055, None),
    (-2.534, 0.222, 1.6613),
    (-3.477, 0.097, None),
    (-7.281, 0.225, 1.545),  # 5
    (2.27, 0.338, None),
    (2.572, 0.198, 1.545),
    (1.847, 0.801, None),
    (-5.834, 0.368, 1.64),
    (-4.193, 0.759, None),  # 10
    (-3.877, 0.829, 1.545),
    (-15.003, 0.261, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.309, None),  # 14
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
