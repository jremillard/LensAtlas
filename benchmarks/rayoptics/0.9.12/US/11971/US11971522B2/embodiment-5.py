"""Miniature camera lens, 6 elements, 6.08 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.4705, -0.0036878, -0.038728, 0.12155, -0.23343, 0.27286, -0.19853, 0.088043, -0.021886, 0.0023504),
    3: (99.0, -0.0064552, 0.030095, -0.076261, 0.09278, -0.058713, 0.014925, 0.0030873, -0.0027925, 0.0005069),
    4: (-19.9544, -0.092423, 0.22522, -0.68595, 1.3504, -1.7443, 1.4731, -0.78226, 0.23642, -0.030918),
    5: (-3.9414, -0.057631, 0.46966, -1.8621, 4.5578, -7.2445, 7.3973, -4.6542, 1.6372, -0.2458),
    6: (-2.263, -0.029211, 0.24901, -1.0541, 2.7778, -4.6997, 5.0244, -3.2623, 1.1714, -0.17818),
    7: (-56.2994, -0.0002866, -0.020075, -0.099492, 0.36315, -0.67455, 0.75227, -0.50158, 0.18365, -0.028419),
    8: (6.0675, 0.20817, -0.62925, 0.63644, 0.26025, -2.8386, 5.1579, -4.6331, 2.1586, -0.41587),
    9: (-17.7174, 0.50978, -1.7433, 3.872, -6.3323, 6.9789, -4.9828, 2.2223, -0.56418, 0.06217),
    10: (-84.7599, 0.2849, -1.1013, 2.2953, -3.2347, 2.9114, -1.6146, 0.52162, -0.086996, 0.0054122),
    11: (88.0388, -0.13392, 0.048607, -0.099244, 0.26358, -0.41985, 0.3899, -0.20783, 0.058462, -0.0066911),
    12: (-4.5127, -0.26562, 0.45959, -0.43956, 0.36315, -0.25733, 0.13231, -0.042949, 0.0077563, -0.00059482),
    13: (-99.0, -0.19603, 0.29016, -0.24041, 0.13254, -0.060147, 0.023846, -0.0068312, 0.0011358, -8.1244e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1, None),  # 1
    (2.1179, 0.7201, 1.53),
    (1483.6488, 0.1993, None),
    (2.7483, 0.2, 1.61),
    (1.2463, 0.129, None),  # 5
    (2.1001, 0.8714, 1.53),
    (5.3237, 1.2686, None),
    (-3.1826, 0.2202, 1.53),
    (-2.5219, 0.1155, None),
    (13.6949, 0.3181, 1.61),  # 10
    (17.4816, 0.1681, None),
    (-3.4015, 0.2, 1.53),
    (-164.9617, 0.4659, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.9137, None),  # 15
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
print(json.dumps(out))
