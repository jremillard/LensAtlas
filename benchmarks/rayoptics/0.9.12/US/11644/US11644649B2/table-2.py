"""Miniature camera lens, 6 elements, 6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0634, -0.0042582, 0.0016825, -0.0080995, 0.016796, -0.018409, 0.0086347, -0.0015101),
    2: (99.0, -0.03617, 0.17683, -0.37406, 0.4239, -0.25831, 0.08011, -0.0099525),
    3: (7.9293, -0.060464, 0.1682, -0.33883, 0.39113, -0.19181, 0.016188, 0.0088062),
    4: (0.5036, -0.021117, 0.0058446, 0.032881, 0.070466, -0.050782, 0.08668, -0.084582),
    5: (-0.3843, -0.030383, -0.10942, 0.33132, -0.32102, 0.51192, -0.42698, 0.10402),
    6: (0.2045, -0.033342, -0.094929, 0.19978, 0.19881, -0.63976, 0.90328, -0.46928),
    7: (-33.2814, -0.020375, 0.0085357, -0.21299, 0.55531, -0.72471, 0.50316, -0.13675),
    8: (1.6424, -9.0181e-05, -0.025674, -0.024324, 0.010278, 0.065402, -0.099224, 0.044117),
    9: (3.0181, 0.025048, -0.14811, 0.049647, 0.051803, -0.083869, 0.032472, 0.0040855),
    10: (3.9027, 0.055949, -0.15161, 0.11723, -0.053687, 0.010791, 0.0028484, -0.0011526),
    11: (-0.3171, 0.0025343, -0.0087484, 0.012141, -0.0065424, 0.002056, -0.00033183, 2.1208e-05),
    12: (0.7174, -0.056017, 0.010688, -0.0010734, 0.00025977, -8.9456e-05, 5.0073e-06, 1.4183e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6786, 0.8353, 1.55),  # 1
    (95.3012, 0.03, None),
    (6.3737, 0.21, 1.67),
    (2.1842, 0.3089, None),
    (2.1435, 0.21, 1.55),  # 5
    (2.0879, 0.4695, None),
    (-7.4622, 0.3225, 1.65),
    (-3.7281, 0.969, None),
    (-2.4937, 0.21, 1.55),
    (-4.8812, 0.8728, None),  # 10
    (-2.7998, 0.2878, 1.55),
    (-8.6801, 0.287, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2872, None),  # 14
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
