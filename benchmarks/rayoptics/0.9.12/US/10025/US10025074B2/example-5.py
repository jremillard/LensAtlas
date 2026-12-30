"""Miniature camera lens, 6 elements, 4.085 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (0.1628, 0.0, -0.0048659, 0.0, 0.0132146, 0.0, -0.0367945, 0.0, 0.0267131, 0.0, -0.00207351, 0.0, -0.00992828, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (10.0, 0.0, -0.0209606, 0.0, 0.0193505, 0.0, -0.00311485, 0.0, -0.0270219, 0.0, 0.0121655, 0.0, -0.00596243, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-10.0, 0.0, -0.0220114, 0.0, 0.0483575, 0.0, -0.0396278, 0.0, 0.0945418, 0.0, -0.141545, 0.0, 0.101735, 0.0, -0.0290403, 0.0, 0.0, 0.0, 0.0),
    6: (-20.0, 0.0, 0.0745178, 0.0, 0.0921614, 0.0, -0.638556, 0.0, 1.85991, 0.0, -2.73398, 0.0, 2.05419, 0.0, -0.613763, 0.0, 0.0, 0.0, 0.0),
    7: (-10.0, 0.0, -0.0173509, 0.0, -0.0600548, 0.0, 0.0138364, 0.0, 0.0326878, 0.0, -0.104093, 0.0, 0.0790389, 0.0, -0.00566629, 0.0, 0.0, 0.0, 0.0),
    8: (10.0, 0.0, -0.0661809, 0.0, -0.0104208, 0.0, 0.0486908, 0.0, -0.135727, 0.0, 0.0771134, 0.0, 0.00952464, 0.0, -0.010228, 0.0, 0.0, 0.0, 0.0),
    9: (-10.0, -0.000847332, -0.176463, -0.154928, 0.319294, 0.0173265, -0.164588, -0.0757615, 0.0283133, 0.0581984, 0.0136016, 0.00096255, -0.00349911, -0.0186706, -0.0100859, 0.0093314, 0.0125272, 0.00747234, -0.0117022),
    10: (0.5526, 0.0229791, -0.261411, 0.0827372, 0.0507384, 0.014119, -0.0299821, -0.00780697, -0.00980218, 0.00348741, 0.00162445, 0.0020122, 0.00439038, 0.00148247, -0.000492651, -0.00125568, -0.00095858, -5.51214e-05, 0.000390407),
    11: (9.9966, -0.0181143, 0.0226706, -0.106287, 0.033986, 0.0294021, 0.000520691, -0.0132349, -0.00303724, 0.00304846, -0.00199515, 0.00179793, -0.00111006, 0.000667673, 0.000276693, -5.42444e-05, -0.000162684, -2.36106e-05, 3.30502e-05),
    12: (-8.3059, -0.0634832, 0.00210167, -0.00225449, -0.0227436, 0.0122716, 0.0120061, -0.00113261, -0.00231183, -0.000611774, -0.00017226, 0.000281394, 6.0918e-05, -5.62465e-05, 6.43975e-07, 3.5748e-06, 1.62846e-06, -1.39081e-07, -2.84321e-07),
    13: (0.2723, -0.1088, -0.324152, 0.155031, 0.0337707, -0.00553883, -0.0114338, 0.000491083, 0.00129909, 2.63462e-05, -0.000110439, 1.74156e-06, 5.44795e-06, -6.66036e-07, 7.39889e-09, -8.02443e-10, -1.79188e-09, -1.61528e-10, 1.68421e-10),
    14: (-8.0033, 0.0596387, -0.224754, 0.109051, 0.0283634, -0.0382697, 0.00840073, 0.00019494, 0.000216244, 4.92967e-05, -0.000119146, -2.76325e-06, 1.23642e-05, -3.39262e-07, -3.74449e-07, -3.75678e-09, 2.24776e-10, 3.44664e-10, 1.93676e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.29, None),  # 1
    (0.0, -0.29, None),
    (1.722, 0.604, 1.543),
    (17.431, 0.03, None),
    (7.3719, 0.217, 1.65),  # 5
    (3.0671, 0.37, None),
    (-61.5151, 0.4, 1.543),
    (-31.211, 0.138, None),
    (7.4295, 0.332, 1.635),
    (4.4325, 0.335, None),  # 10
    (11.9946, 0.72, 1.534),
    (-2.4448, 0.565, None),
    (3.7063, 0.47, 1.534),
    (1.1708, 0.58, None),
    (0.0, 0.11, 1.514),  # 15
    (0.0, 0.21, None),  # 16
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[4]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
print(json.dumps(out))
