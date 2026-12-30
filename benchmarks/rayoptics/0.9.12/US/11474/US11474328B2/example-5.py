"""Miniature camera lens, 6 elements, 4.77 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.75154, 0.018797, -0.0024137, 0.023435, -0.035237, 0.026429, -0.0090451, 0.00081844),
    3: (47.474, -0.14069, 0.30019, -0.4941, 0.5702, -0.43367, 0.18633, -0.034442),
    4: (97.527, -0.15696, 0.42609, -0.7524, 0.95218, -0.78429, 0.36675, -0.072805),
    5: (-20.651, -0.017659, 0.28536, -0.71209, 1.1764, -1.1881, 0.65829, -0.15144),
    6: (58.15, -0.12828, 0.13778, -0.42443, 0.72366, -0.80448, 0.48829, -0.11727),
    7: (86.08, -0.14116, 0.19184, -0.41122, 0.54034, -0.43689, 0.19512, -0.03204),
    8: (-30.881, -0.19294, 0.16049, -0.095454, 0.019503, 0.0093156, -0.0047902, 0.00056506),
    9: (-8.8588, -0.18496, 0.09197, -0.032869, -0.0038301, 0.0080034, -0.0022142, 0.00018229),
    10: (-0.31743, -0.014349, -0.018839, 0.012083, -0.0068625, 0.00050504, 0.00035576, -5.1772e-05),
    11: (-4.6974, 0.030476, -0.0097082, 0.016091, -0.014807, 0.0052286, -0.00081746, 4.7966e-05),
    12: (-0.66167, 0.043174, -0.020758, 0.0092553, -0.0019821, 0.00023059, -1.418e-05, 3.6756e-07),
    13: (-92.216, -0.018642, 0.0019625, -0.00017856, -2.7665e-05, 7.4236e-06, -4.8628e-07, 9.0375e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.553, None),  # 1
    (1.753, 0.885, 1.54),
    (8.804, 0.049, None),
    (11.924, 0.237, 1.67),
    (3.925, 0.365, None),  # 5
    (-305.149, 0.242, 1.67),
    (-146.475, 0.368, None),
    (6.272, 0.363, 1.54),
    (3.451, 0.292, None),
    (7.84, 0.571, 1.54),  # 10
    (-2.206, 0.767, None),
    (-1.886, 0.4, 1.54),
    (7.542, 0.308, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.424, None),  # 15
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
