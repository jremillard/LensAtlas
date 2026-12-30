"""Miniature camera lens, 4 elements, 2.618 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-136.51, 0.28301, -0.64209, -3.1114, 11.973, 3.2112, -65.753, 74.06),
    2: (-4.244, -0.41972, 0.81231, -0.57263, -2.144, 5.0182, -3.5534, 0.53833),
    3: (-190.89, 0.034425, -0.54402, 1.8413, -1.9315, -0.82833, 3.2918, -1.7737),
    4: (0.19372, -0.13747, -0.079812, 0.4342, -0.51821, -0.31919, 1.174, -0.59153),
    5: (-10.383, 0.028293, -0.030335, -0.22678, 0.37445, 0.029344, -0.63678, 0.47308),
    6: (-0.80712, 0.3569, -0.46833, 0.5263, -0.37032, 0.094749, 0.024177, 0.0064828),
    7: (-10.826, -0.16207, -0.042215, 0.14934, -0.15957, 0.094498, -0.028179, 0.0033086),
    8: (-3.9435, -0.18915, 0.12099, -0.063003, 0.020335, -0.003738, 0.0003355, -9.5155e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.133, 0.68, 1.54),  # 1
    (-2.04, 0.029, None),
    (3.407, 0.311, 1.64),
    (1.532, 0.491, None),
    (-1.923, 0.597, 1.54),  # 5
    (-0.817, 0.065, None),
    (1.36, 0.402, 1.54),
    (0.633, 0.5, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.514, None),  # 10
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
