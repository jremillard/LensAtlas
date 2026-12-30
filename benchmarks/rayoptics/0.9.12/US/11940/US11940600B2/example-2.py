"""Wide-angle lens, 7 elements, 2.01 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-27.9273, 0.31897, -0.38237, 0.3452, -0.22192, 0.092845, -0.02257, 0.0023943, 0.0, 0.0),
    2: (-14.1222, 0.90639, -1.3545, 1.9493, -2.1799, 1.372, -0.58443, 0.18685, 0.0, 0.0),
    3: (1.713, 0.18354, -0.5526, 1.3495, -2.9243, 3.8286, -3.5535, 1.8803, 0.0, 0.0),
    4: (4.6637, 0.18408, -0.32589, 3.0823, -14.495, 40.691, -61.416, 44.452, 0.0, 0.0),
    6: (3.3434, 0.071627, -0.79409, 11.971, -114.39, 661.44, -2369.0, 5099.5, -6038.5, 3014.4),
    7: (5.4627, -0.49681, 0.98532, -4.9952, 16.643, -42.216, 80.491, -100.55, 68.814, -19.619),
    8: (-41.2818, -0.95208, 2.9751, -16.236, 70.265, -219.74, 460.92, -595.06, 423.81, -127.05),
    9: (-36.0002, -0.69637, 3.2187, -13.187, 36.307, -64.313, 71.818, -47.214, 15.754, -1.7554),
    10: (-99.0, -0.32607, 2.6178, -12.286, 34.759, -61.878, 69.925, -48.576, 18.928, -3.1812),
    11: (5.4489, -0.0096563, 0.90054, -5.4958, 16.848, -30.592, 34.161, -23.153, 8.8038, -1.4531),
    12: (-99.0, -0.043013, 0.56093, -3.7799, 12.759, -24.026, 26.838, -17.759, 6.4598, -1.0015),
    13: (-0.2084, -0.37468, 1.7928, -4.7929, 8.8952, -10.748, 8.3339, -3.9631, 1.0402, -0.11424),
    14: (-7.7113, -0.40453, 0.50066, -0.67529, 0.70868, -0.52887, 0.24195, -0.057751, 0.0053637, 1.0477e-05),
    15: (-3.2473, -0.22862, 0.22593, -0.16948, 0.089267, -0.032513, 0.007983, -0.001256, 0.00011388, -4.5119e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.0618, 0.3298, 1.54),  # 1
    (11.4121, 0.2416, None),
    (1.7191, 0.3652, 1.64),
    (2.5197, 0.2181, None),
    (0.0, 0.0319, None),  # 5
    (2.7135, 0.6893, 1.55),
    (-2.9074, 0.0773, None),
    (42.9926, 0.24, 1.67),
    (2.6078, 0.024, None),
    (4.9321, 0.3419, 1.55),  # 10
    (-10.7494, 0.024, None),
    (-18.5754, 0.5865, 1.55),
    (-1.4098, 0.1948, None),
    (1.0306, 0.4277, 1.54),
    (0.6541, 0.5307, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.5213, None),  # 17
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
