"""Wide-angle lens, 6 elements, 1.87 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.093  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (60.7497, 0.0012169, -7.5778e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.0993, 0.013264, -0.0031907, -0.0017399, 0.00051376, 8.1654e-05, -3.9222e-05, 3.4064e-06),
    3: (-1.5357, 0.031206, -0.034094, 0.0068593, 0.0, 0.0, 0.0, 0.0),
    4: (-0.0461, 0.089257, -0.23116, 1.1425, -3.2946, 5.6192, -5.0693, 1.9179),
    6: (-99.99, 0.034758, -0.68627, 4.4545, -16.236, 33.443, -36.372, 16.228),
    7: (1.8949, -0.097433, 0.10392, -0.11837, 0.091187, -0.038504, 0.0057679, 0.00062938),
    8: (-10.7332, -0.019591, 0.0084483, -0.005007, 0.0024026, -0.00052098, 3.6338e-05, 7.9273e-07),
    9: (-12.7129, -0.00024605, -0.023907, 0.020174, -0.010669, 0.0033449, -0.00054244, 3.4955e-05),
    10: (-99.99, 0.043327, -0.049661, 0.032583, -0.013834, 0.0035526, -0.00050514, 3.0185e-05),
    11: (2.4954, -0.03314, 0.027989, -0.013275, 0.0051938, -0.0012587, 0.00015673, -7.6864e-06),
    12: (-5.4782, -0.025125, 0.0048594, -0.00082862, 0.00014158, -1.3388e-05, 5.5893e-07, -6.6044e-09),
    13: (-0.3373, -0.060891, 0.011325, -0.0016984, 0.00014581, -5.3341e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (44.4393, 0.984, 1.53),  # 1
    (1.6961, 1.1084, None),
    (1.994, 0.4688, 1.62),
    (1.5108, 0.6293, None),
    (0.0, 0.0626, None),  # 5
    (-273.6515, 1.1054, 1.53),
    (-2.3412, 0.4505, None),
    (2.3227, 0.7891, 1.53),
    (3.1163, 0.3297, None),
    (58.5452, 0.9042, 1.53),  # 10
    (-4.8976, 0.2549, None),
    (2.0235, 1.2909, 1.53),
    (2.6922, 0.5905, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.8125, None),  # 15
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
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
print(json.dumps(out))
