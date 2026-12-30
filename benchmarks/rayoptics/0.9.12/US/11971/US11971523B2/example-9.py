"""Miniature camera lens, 8 elements, 4.26 mm, f/1.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0279, -0.00337, 0.012946, -0.05005, 0.093252, -0.10468, 0.070526, -0.02752, 0.00567, -0.00047),
    2: (5.2875, 0.004381, -0.06078, 0.22416, -0.55895, 0.84604, -0.79061, 0.44416, -0.13664, 0.017481),
    3: (73.6325, -0.12412, 0.076003, -0.15842, 0.31396, -0.47569, 0.49424, -0.32502, 0.12079, -0.01946),
    4: (0.2109, -0.12019, 0.07173, -0.05208, -0.03358, 0.11136, -0.11048, 0.061857, -0.02018, 0.002912),
    5: (0.8586, -0.01573, 0.01183, -0.01201, -0.01572, 0.01924, -0.00385, -0.00243, 0.001853, -0.00051),
    6: (3.3538, 0.015451, -0.06401, 0.12687, -0.18076, 0.18979, -0.14251, 0.070574, -0.01907, 0.001963),
    7: (80.0, 0.071451, -0.10965, 0.11927, -0.07452, -0.01266, 0.0536, -0.03086, 0.006862, -0.00046),
    8: (-80.0, 0.028647, -0.06862, 0.088604, -0.10263, 0.091703, -0.07609, 0.049378, -0.0179, 0.002573),
    9: (70.2959, -0.05403, -0.12643, 0.30203, -0.45416, 0.52225, -0.43826, 0.23501, -0.06951, 0.008549),
    10: (-80.0, -0.01558, -0.17177, 0.33974, -0.42314, 0.40068, -0.27995, 0.13002, -0.03471, 0.004018),
    11: (5.6433, 0.011195, -0.07461, 0.046167, 0.011087, -0.05864, 0.058559, -0.03005, 0.007989, -0.00087),
    12: (32.2618, -0.01053, -0.03062, 0.016732, -0.00786, -7.1e-05, 0.002483, -0.00155, 0.000412, -4.3e-05),
    13: (33.5624, -0.07155, -0.06176, 0.067794, -0.10138, 0.10704, -0.07041, 0.02794, -0.00616, 0.000579),
    14: (19.6311, 0.016204, -0.04434, 0.024199, -0.00558, -0.00047, 0.000594, -0.00015, 1.58e-05, -6.5e-07),
    15: (-4.3041, -0.00735, 0.019562, -0.00023, -0.007, 0.00398, -0.00115, 0.000196, -1.9e-05, 8.1e-07),
    16: (-8.1282, -0.05202, 0.027959, -0.01136, 0.003275, -0.00066, 9.17e-05, -8.3e-06, 4.4e-07, -1e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.1585, 0.491, 1.54),  # 1
    (6.1804, 0.2653, None),
    (11.0476, 0.2, 1.7),
    (2.5398, 0.067, None),
    (3.3893, 0.5764, 1.62),  # 5
    (-4.4242, 0.1207, None),
    (63.8157, 0.2, 1.61),
    (-100.0, 0.3285, None),
    (-19.6876, 0.188, 1.7),
    (72.6388, 0.2278, None),  # 10
    (6.6793, 0.4631, 1.75),
    (9.6326, 0.5799, None),
    (9.8989, 0.5147, 1.54),
    (11.9167, 0.2152, None),
    (-5.4485, 0.5682, 1.72),  # 15
    (4.3298, 0.1741, None),
    (0.0, 0.2, 1.52),
    (0.0, 0.1, None),  # 18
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
print(json.dumps(out))
