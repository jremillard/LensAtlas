"""Miniature camera lens, 6 elements, 4.69 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-8.32789, 0.221182, -0.185681, 0.235598, -0.174705, 0.0724179, 0.00332492),
    3: (-1.0, 0.0372194, 0.0394423, -0.102993, 0.254376, -0.266069, 0.144916),
    4: (0.0, -0.0308691, -0.0639627, 0.320677, -0.910919, 1.20563, -0.611205),
    5: (7.24331, -0.0621778, -0.0091435, 0.116248, -0.341291, 0.412557, -0.218791),
    6: (1.17785, 0.0313199, 0.0326528, 0.038547, -0.0299492, -0.00377136, 0.0),
    7: (-33.8505, 0.00615749, 0.0103855, -0.00134614, 0.00735448, -0.00448894, 0.0),
    8: (0.0, -0.12579, -0.205072, 0.346984, -0.426194, 0.175683, 0.0),
    9: (0.0, -0.0655916, -0.149092, 0.120463, -0.0600204, 0.0187753, 0.0),
    10: (3.66546, 0.0289743, 0.022472, -0.213283, 0.314078, -0.168254, 0.0323478),
    11: (-3.64247, -0.133698, 0.119969, -0.115776, 0.0673953, -0.0173701, 0.00153474),
    12: (-2.85962, -0.0153453, -0.0295018, 0.0122222, -0.000759983, -0.000203856, 2.38432e-05),
    13: (-10.8704, -0.056275, 0.016051, -0.00613849, 0.00153415, -0.000203677, 1.10959e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.272, None),  # 1
    (1.710713, 0.657, 1.544),
    (18.227625, 0.14, None),
    (18.361597, 0.284, 1.65),
    (3.058182, 0.08, None),  # 5
    (5.593658, 0.382, 1.544),
    (10.362361, 0.493, None),
    (106.73958, 0.321, 1.544),
    (32.173517, 0.167, None),
    (-2.901217, 0.963, 1.544),  # 10
    (-1.027778, 0.35, None),
    (-4.551703, 0.474, 1.544),
    (1.69492, 0.7, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.335, None),  # 15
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
