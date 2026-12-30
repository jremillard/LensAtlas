"""Miniature camera lens, 6 elements, 3.89 mm, f/1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-0.1537, -0.0026734, 0.028788, -0.072274, 0.085703, -0.057152, 0.01665, -0.0035232, 0.0),
    2: (63.0, -0.084725, 0.33439, -0.73929, 0.99071, -0.82584, 0.37933, -0.07332, 0.0),
    3: (-46.0784, -0.11471, 0.48883, -1.0638, 1.6099, -1.5274, 0.81892, -0.18189, 0.0),
    4: (3.886, -0.1437, 0.28794, -0.77661, 1.7014, -2.6215, 2.3181, -0.88852, 0.0),
    5: (-23.354, -0.089901, -0.045815, -0.023247, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (42.3839, -0.060134, 4.6464e-05, -0.078916, 0.05419, 0.0, 0.0, 0.0, 0.0),
    7: (-0.8015, -0.064395, 0.21801, -0.32314, 0.26246, -0.084115, 0.0, 0.0, 0.0),
    8: (63.0, -0.32835, 0.47779, -0.53872, 0.41605, -0.16523, 0.020296, 0.0045789, -0.0011097),
    9: (-10.3402, -0.085144, 0.11929, -0.15989, 0.090814, -0.024491, 0.0031003, -0.00013241, -2.3646e-06),
    10: (63.0, 0.0062894, 0.081076, -0.12829, 0.077382, -0.025977, 0.0051928, -0.00057529, 2.6962e-05),
    11: (-4.1924, -0.39261, 0.2881, -0.12956, 0.032272, -0.0025605, -0.00057328, 0.0001402, -8.7706e-06),
    12: (-1.3297, -0.34135, 0.23259, -0.12287, 0.043972, -0.010001, 0.0013633, -0.00010026, 3.0191e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5356, 0.7668, 1.55),  # 1
    (98.6466, 0.0514, None),
    (5.3478, 0.25, 1.67),
    (2.1524, 0.3725, None),
    (14.4638, 0.4038, 1.52),  # 5
    (-11.6239, 0.1876, None),
    (-2.2134, 0.3362, 1.65),
    (-18.9532, 0.0739, None),
    (2.6539, 0.5942, 1.65),
    (-128.1819, 0.1282, None),  # 10
    (2.1082, 0.5646, 1.54),
    (1.3621, 0.6503, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.2485, None),  # 14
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
