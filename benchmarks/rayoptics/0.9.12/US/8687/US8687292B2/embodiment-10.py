"""Miniature camera lens, 6 elements, 3.2 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (2.834, -0.07048, 0.22492, -0.52497, 0.45921, -0.15691, 0.0, 0.0),
    2: (-4.8095, -0.10015, 0.89371, -1.9763, 1.7809, -0.41543, 0.0, 0.0),
    4: (-1.868, -0.13063, 0.79423, -1.7299, 1.6046, -0.54239, 0.0, 0.0),
    5: (0.0, -0.19429, -0.093708, 0.15989, -0.20472, -0.25973, 0.35845, 0.0),
    6: (0.0, -0.26177, -0.12458, -0.22011, 0.04303, 0.2622, -0.043999, 0.0),
    7: (-15.668, -0.29526, -0.11239, -0.057691, 0.2624, -0.081769, -0.006845, 0.0),
    8: (-2.3292, -0.3838, 0.096448, 0.4976, -0.68021, 0.54383, -0.18215, 0.0),
    9: (0.55512, -0.28622, 0.28447, -5.4578e-05, -0.11338, 0.053163, 0.0032618, 0.0),
    10: (-14.135, 0.07144, -0.13602, 0.082955, -0.031862, 6.106e-05, 0.0019378, 0.0),
    11: (-1.0, 0.24203, -0.36245, 0.30668, -0.17315, 0.060409, -0.011492, 0.00089578),
    12: (-4.2043, -0.18277, 0.030499, 0.018059, -0.0099588, 0.0022856, -0.00023351, -2.5947e-06),
    13: (-2.5566, -0.18489, 0.10128, -0.043474, 0.01292, -0.0024295, 0.0002572, -1.1701e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.646, 0.25, 1.633),  # 1
    (2.353, 0.165, None),
    (0.0, -0.125, None),
    (1.825, 0.493, 1.535),
    (11.517, 0.217, None),  # 5
    (22.861, 0.422, 1.535),
    (-2.932, 0.283, None),
    (-0.814, 0.395, 1.64),
    (-1.968, 0.03, None),
    (2.157, 0.518, 1.535),  # 10
    (26.055, 0.171, None),
    (1.402, 0.751, 1.535),
    (1.214, 0.45, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.503, None),  # 15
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
