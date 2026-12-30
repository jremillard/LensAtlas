"""Miniature camera lens, 6 elements, 9.959 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22
    1: (0.0480038, -7.85e-05, -0.000273, 0.0, 0.0001605, -4.95e-05, -3.28e-05, 3.02e-05, -1.05e-05, 1.71e-06, -1.11e-07),
    2: (0.0, 0.0013994, -0.008389, 0.0, 0.0064487, -0.002812, 0.000698, -9.09e-05, 4.66e-06, 0.0, 0.0),
    3: (0.0, -0.006251, -0.008233, 0.0, 0.0069945, -0.002828, 0.0006591, -7.06e-05, 1.95e-06, 0.0, 0.0),
    4: (-0.715905, -0.006136, -0.000882, 0.0, 0.0004186, 0.0008413, -0.000525, 0.0001355, -8.69e-06, 0.0, 0.0),
    5: (0.0, -0.013117, -0.003792, 0.0, 0.0008546, -0.000129, -4.06e-05, 4.89e-05, -4.13e-06, 0.0, 0.0),
    6: (0.0, -0.008735, -0.00583, 0.0, 0.0042627, -0.00268, 0.0010559, -0.000204, 1.68e-05, 0.0, 0.0),
    7: (0.0, 0.0148376, -0.008931, 0.0, 0.0011909, 0.0049941, -0.005003, 0.002311, -0.000593, 8.18e-05, -4.78e-06),
    8: (0.0, -0.068349, 0.0371692, 0.0, -0.019765, 0.009314, -0.003302, 0.0007687, -0.000107, 7.54e-06, -1.77e-07),
    9: (-3.92451, -0.100902, 0.0346864, 0.0, -0.008315, 0.0016309, -0.000305, -7.38e-07, 1.59e-05, -2.96e-06, 1.73e-07),
    10: (-6.643618, -0.044392, 0.0364558, 0.0, -0.016181, 0.005735, -0.001638, 0.0003224, -3.88e-05, 2.54e-06, -6.95e-08),
    11: (-9.176305, -0.006622, 0.0231065, 0.0, -0.014422, 0.0047046, -0.00095, 0.0001228, -9.87e-06, 4.48e-07, -8.76e-09),
    12: (0.0, -0.009551, -0.004653, 0.0, 0.0022904, -0.000625, 0.0001102, -1.27e-05, 9.26e-07, -3.85e-08, 7.04e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.874, 1.302, 1.5343),  # 1
    (14.836, 0.05, None),
    (5.355, 0.34, 1.6714),
    (3.216, 0.772, None),
    (20.517, 0.556, 1.567),  # 5
    (29.654, 0.85, None),
    (-3.167, 0.4, 1.6714),
    (-10.24, 0.17, None),
    (5.158, 0.819, 1.567),
    (-1.637, 0.144, None),  # 10
    (-1.903, 0.5, 1.5343),
    (8.431, 0.408, None),
    (0.0, 0.21, 1.5231),
    (0.0, 3.979, None),  # 14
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
