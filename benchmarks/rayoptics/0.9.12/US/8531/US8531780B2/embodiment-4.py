"""Miniature camera lens, 4 elements, 4.16 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.391, 0.0152435, -0.00327144, 0.00019416, -1.92003e-06, -2.03381e-07, 0.0, 0.0),
    2: (-1.06464, 0.0321077, -0.000748317, -0.001855, 0.00059805, -0.00012638, 7.27083e-06, 0.0),
    3: (-1.05501, 0.0141251, 0.00403454, -0.00135668, 0.00120877, -0.00061799, 0.00024422, -3.06762e-05),
    4: (-1.80074, 0.00551501, 0.00389984, -0.00183982, 0.00104995, -5.32376e-05, -6.5362e-05, 1.09514e-05),
    6: (-1.0, -0.158683, 0.0962742, -0.0439444, 0.0159901, -0.00997343, 0.00466106, -0.000938111),
    7: (-14.1452, -0.0771792, 0.0405792, -0.00184316, -0.00569139, 0.00202829, -3.64834e-05, -7.14048e-05),
    8: (-1.0, -0.00367721, -0.014967, 0.0189974, -0.00541236, -0.000705078, 0.000649436, -9.96671e-05),
    9: (-0.523762, 0.0127882, 0.00672717, -0.00528583, 0.00482473, -0.00206127, 0.000475093, -4.91615e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.16472, 0.991, 1.53),  # 1
    (1.0628, 3.16, None),
    (2.47419, 1.036, 1.544),
    (-7.0758, 0.113, None),
    (0.0, 0.749, None),  # 5
    (-22.2353, 0.3, 1.634),
    (2.68078, 0.133, None),
    (8.9188, 0.861, 1.544),
    (-2.54761, 3.0, None),
    (0.0, 0.3, 1.517),  # 10
    (0.0, 0.5, None),
    (0.0, 0.4, 1.517),
    (0.0, 0.459, None),  # 13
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
