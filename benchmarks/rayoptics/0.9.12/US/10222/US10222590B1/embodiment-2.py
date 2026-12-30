"""Miniature camera lens, 7 elements, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (2.3552, -0.013275, -0.016866, -0.00028657, 0.0083673, -0.0049639, -0.00032715, 0.0012544),
    2: (-0.48024, -0.003152, -0.0054234, -0.0013858, 0.0018456, 0.0072578, 0.0078979, -0.00040664),
    3: (-1.3493, -0.013926, -0.002799, -0.001116, 0.0022051, 0.00081335, 0.0011631, 0.0092962),
    4: (117.63, -0.041762, -0.0034897, 0.0025493, -0.0041758, -0.0058997, -0.0037165, 0.0076017),
    5: (0.0, 0.012664, 0.012669, 0.0011506, -0.0087676, -0.00058241, 0.0013497, -0.00090561),
    6: (0.0, -0.0066313, 0.0066133, 0.0027916, -0.0012536, -0.004726, -0.0011957, -0.00051354),
    7: (-78.572, -0.11896, -0.016637, -0.012272, 0.0090452, 0.0055383, -0.00030045, -0.0022041),
    8: (9.2617, -0.079214, -0.0016067, 0.00094618, -0.0003354, 0.00021904, 0.0, 0.0),
    9: (-16.216, 0.0038092, 0.014644, -0.0075387, 0.00015595, 0.00057814, 1.3571e-05, -2.5252e-05),
    10: (-2.7425, -0.063449, 0.019533, -0.0018268, 0.00040162, -1.0248e-05, 6.4244e-06, 5.8005e-06),
    11: (9.8585, -0.033646, 0.0013517, 5.3911e-05, -2.0204e-05, 4.586e-06, 1.0886e-06, 1.3813e-07),
    12: (-2.0666, -0.002745, -0.00011554, -1.3384e-05, -4.01e-06, 4.499e-07, 7.3911e-08, 1.6911e-08),
    13: (-2.7502, -0.0008904, -8.8823e-05, 1.2375e-06, 2.8833e-06, 7.4463e-08, -9.3377e-10, -1.3752e-09),
    14: (-4.3744, -0.014826, 0.0021286, -0.00018379, 9.9405e-06, 9.0435e-08, -7.3021e-09, -2.8753e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.941, 0.18, 1.7225),  # 1
    (2.632, 0.04, None),
    (2.438, 0.633, 1.5441),
    (-14.061, 0.03, None),
    (5.472, 0.304, 1.6713),  # 5
    (4.661, 0.424, None),
    (11.277, 0.55, 1.6713),
    (5.019, 0.351, None),
    (-6.002, 1.049, 1.5441),
    (-1.079, 0.02, None),  # 10
    (7.977, 0.513, 1.5441),
    (4.869, 0.1, None),
    (4.874, 0.531, 1.5441),
    (1.123, 1.015, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.196, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
