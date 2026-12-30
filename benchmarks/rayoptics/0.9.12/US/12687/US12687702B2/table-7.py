"""Wide-angle lens, 7 elements, 2.85 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-2693.3, 0.0049673, -0.00079358, 0.0001137, -1.2654e-05, 9.7904e-07, -5.0307e-08, 1.6464e-09, -3.1145e-11, 2.5946e-13),
    5: (0.33056, 0.0055759, 0.0002182, -0.00067956, 0.00033141, -8.739e-05, 1.3823e-05, -1.3132e-06, 6.9259e-08, -1.5567e-09),
    6: (30.698, -0.0015349, -0.0005597, 0.00028044, -9.3241e-05, 1.8456e-05, -2.2241e-06, 1.5605e-07, -5.4725e-09, 6.0582e-11),
    7: (-13.775, -0.0046554, 0.00035219, 3.1243e-05, -3.4931e-05, 1.2539e-05, -2.5455e-06, 3.0136e-07, -1.9317e-08, 5.1655e-10),
    10: (-91.862, -0.0013818, 0.00032207, -0.00040884, 0.00021749, -6.7563e-05, 1.2812e-05, -1.4634e-06, 9.2542e-08, -2.4885e-09),
    11: (-0.10537, -0.016929, 0.0044523, -0.00045803, -0.0001986, 9.0115e-05, -1.7217e-05, 1.8119e-06, -1.0231e-07, 2.435e-09),
    12: (-0.10537, -0.016929, 0.0044523, -0.00045803, -0.0001986, 9.0115e-05, -1.7217e-05, 1.8119e-06, -1.0231e-07, 2.435e-09),
    13: (-5.3038, -0.0049995, 0.002148, -0.00059008, 0.00010581, -1.3024e-05, 1.0672e-06, -5.5161e-08, 1.6208e-09, -2.0623e-11),
    14: (-3.0012, -0.0043244, 0.0012938, -0.00023684, 3.3304e-05, -3.4464e-06, 2.4781e-07, -1.1716e-08, 3.2644e-10, -4.0526e-12),
    15: (-99.63, -0.0060429, 0.0016143, -0.0002991, 4.2325e-05, -4.1092e-06, 2.6769e-07, -1.1207e-08, 2.6959e-10, -2.7937e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -14.317, None),  # 1
    (14.557, 2.0, 2.0221),
    (4.834, 1.967, None),
    (171.804, 1.038, 1.5365),
    (4.757, 2.128, None),  # 5
    (-20.027, 5.393, 1.6604),
    (-7.43, 1.495, None),
    (10.747, 1.84, 1.497),
    (-5.966, 0.38, None),
    (19.352, 2.583, 1.5365),  # 10
    (-10.752, 0.0, None),
    (-10.752, 0.957, 1.6604),
    (3.984, 0.406, None),
    (4.069, 3.86, 1.5365),
    (-11.375, 0.124, None),  # 15
    (0.0, 0.9, 1.5168),
    (0.0, 2.589, None),  # 17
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
print(json.dumps(out))
