"""Miniature camera lens, 8 elements, 4.07 mm, f/1.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-133.8765, 0.015905, -0.038154, -0.032506, 0.19625, -0.29503, 0.2346, -0.10698, 0.026428, -0.0027452),
    2: (99.0, 0.072785, -0.30145, 0.55459, -0.55965, 0.30162, -0.047517, -0.035843, 0.020332, -0.0032042),
    3: (-15.4778, 0.24722, -0.60521, 1.0015, -1.1019, 0.75323, -0.31571, 0.079033, -0.010854, 0.00062968),
    4: (-16.5029, 0.084937, -0.37337, 0.43955, -0.37703, 0.30285, -0.17795, 0.062715, -0.011715, 0.00089268),
    5: (-16.6828, 0.026568, -0.16171, 0.081893, -0.018719, 0.16417, -0.21179, 0.10559, -0.023164, 0.0018231),
    6: (88.7543, -0.11895, 0.22023, -0.4388, 0.59609, -0.50186, 0.25476, -0.075513, 0.012021, -0.00079453),
    7: (42.4148, -0.10653, 0.1976, -0.3258, 0.26992, 0.018474, -0.25959, 0.23987, -0.094912, 0.014219),
    8: (-17.3344, 0.044553, 0.011975, -0.093798, 0.20072, -0.30349, 0.3253, -0.21397, 0.076702, -0.01132),
    9: (-99.0, -0.062612, 0.09756, -0.23491, 0.40744, -0.45176, 0.30674, -0.12146, 0.025574, -0.0022073),
    10: (-0.4524, -0.10104, 0.083646, -0.15243, 0.16955, -0.099552, 0.020465, 0.0075529, -0.0044315, 0.00059633),
    11: (-38.5387, -0.011823, 0.091324, -0.20684, 0.20499, -0.13897, 0.066955, -0.022458, 0.0046324, -0.0004232),
    12: (99.0, -0.0082278, 0.044702, -0.09258, 0.06177, -0.023092, 0.0055585, -0.00086524, 7.87e-05, -3.1275e-06),
    13: (-25.9402, 0.15853, -0.27508, 0.24197, -0.18442, 0.098714, -0.033101, 0.0066768, -0.00074593, 3.5615e-05),
    14: (-40.7698, 0.11264, -0.1341, 0.048345, -0.0065159, -0.00071234, 0.00043841, -7.6366e-05, 6.3279e-06, -2.0919e-07),
    15: (-6.2464, -0.19049, 0.045272, 0.0031217, -0.0023355, 0.00010529, 7.3348e-05, -1.46e-05, 1.1025e-06, -3.0651e-08),
    16: (-3.7504, -0.14297, 0.065908, -0.020948, 0.0048272, -0.00080119, 9.1557e-05, -6.6993e-06, 2.7737e-07, -4.8739e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (31.9514, 0.25, 1.64),  # 1
    (80.7125, 0.055, None),
    (1.9934, 0.3559, 1.55),
    (1.9073, 0.088, None),
    (2.2267, 0.5265, 1.55),  # 5
    (-14.3531, 0.0484, None),
    (8.9155, 0.3271, 1.67),
    (3.1984, 0.4466, None),
    (10.0147, 0.377, 1.65),
    (8.5949, 0.2813, None),  # 10
    (5.6281, 0.4112, 1.55),
    (300.0, 0.1977, None),
    (8.0768, 0.3995, 1.65),
    (8.3277, 0.1, None),
    (1.4541, 0.4838, 1.55),  # 15
    (1.0389, 0.2825, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.6772, None),  # 18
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
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))
