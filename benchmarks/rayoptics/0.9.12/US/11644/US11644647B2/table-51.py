"""Miniature camera lens, 7 elements, 4.32 mm, f/1.691. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.0945, 0.0136, 0.0506, -0.1839, 0.416, -0.5839, 0.51, -0.2705, 0.0795081, -0.009965),
    2: (3.251, -0.0482, 0.0508, -0.085, 0.2198, -0.436, 0.5133, -0.3477, 0.1257908, -0.01888),
    3: (-13.699, -0.1155, 0.1942, -0.4376, 1.335, -2.7707, 3.4839, -2.5718, 1.0289235, -0.172343),
    4: (-4.0179, -0.0945, 0.2406, -0.7546, 2.4023, -4.9111, 6.1463, -4.5679, 1.8551655, -0.316824),
    5: (-6.6783, -0.0675, 0.1229, -0.5308, 1.3347, -2.1668, 2.2329, -1.4059, 0.4923477, -0.072919),
    6: (2.6687, -0.1089, 0.0811, -0.1248, 0.0166, 0.1977, -0.3307, 0.2573, -0.101655, 0.0161788),
    7: (7.0258, -0.2027, 0.0564, -0.0521, 0.0446, -0.0418, 0.0403, -0.0212, 0.0010102, 0.0016206),
    8: (-10.8, -0.1484, 0.0297, -0.0692, 0.1666, -0.2292, 0.2033, -0.1109, 0.0326486, -0.003833),
    9: (-26.465, 0.0072, -0.0015, -0.1473, 0.2748, -0.3047, 0.2171, -0.0939, 0.0218783, -0.002079),
    10: (-1.4915, 0.1141, -0.2124, 0.1883, -0.1127, 0.0475, -0.0129, 0.0021, -0.000178, 6.324e-06),
    11: (-6.8308, 0.0507, -0.1087, 0.0643, -0.0416, 0.0215, -0.0064, 0.0011, -8.99e-05, 3.109e-06),
    12: (-10.262, 0.0544, 0.062, -0.1082, 0.0705, -0.0254, 0.0054, -0.0007, 4.337e-05, -1.18e-06),
    13: (-6.0066, 0.0037, -0.0456, 0.0731, -0.0405, 0.0115, -0.0019, 0.0002, -9.4e-06, 2.077e-07),
    14: (-0.8095, -0.1128, 0.0401, -0.0105, 0.0011, 0.0002, -7e-05, 8e-06, -4.78e-07, 1.015e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8263, 0.7034, 1.546),  # 1
    (7.7056, 0.154, None),
    (4.6213, 0.22, 1.679),
    (2.7291, 0.3146, None),
    (6.6824, 0.4391, 1.546),  # 5
    (11.7185, 0.1811, None),
    (6.8604, 0.25, 1.679),
    (7.462, 0.4065, None),
    (-9.8497, 0.5939, 1.546),
    (-1.887, 0.025, None),  # 10
    (-41.8807, 0.3701, 1.546),
    (-3.7454, 0.2569, None),
    (-2.0634, 0.32, 1.546),
    (2.6116, 0.1554, None),
    (0.0, 0.21, 1.518),  # 15
    (0.0, 0.64, None),  # 16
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
