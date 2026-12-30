"""Miniature camera lens, 7 elements, 7.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0486, -0.00045323, -0.00027, 0.0001843, -4.4108e-05, -0.00045353),
    3: (-30.0, -0.0033914, -0.000171, 4.573e-05, 0.00010275, 0.00016256),
    4: (0.6472, 0.00064604, 0.000996, 0.0021374, 0.0016951, 0.00030695),
    5: (2.7719, 0.0029648, 0.0060077, 0.0025747, 0.0020294, 0.0045689),
    6: (25.0, -0.024016, 0.0191, 0.0034976, 0.0018173, 1.8014e-05),
    7: (-7.1463, 0.0063044, 0.0018941, -0.0006, 8.1452e-05, 0.0011599),
    8: (-27.1159, 0.054439, -0.021962, 0.0023662, 0.0010891, -0.00035463),
    9: (-26.1594, -0.0039991, 0.0011343, 0.0004729, 0.00030047, 0.0004598),
    10: (-30.0, -0.060632, -0.01006, -0.002282, -0.0010476, -0.00076776),
    11: (25.0, -0.0076647, -0.00173, -0.000489, -8.1507e-05, 1.2968e-06),
    12: (-19.1404, 0.0045008, -9.66e-05, -4.8e-05, -1.1152e-05, -2.5418e-06),
    13: (-7.9956, 0.012603, -0.007049, 0.0014325, -0.00010586, -5.7539e-07),
    14: (-6.2194, -0.013941, 0.0004913, 0.0004167, -3.5161e-05, -2.3548e-07),
    15: (20.784, -0.017316, 0.0017296, -0.000135, 1.0863e-05, -6.5496e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.5302, None),  # 1
    (1.7433, 0.7627, 1.55),
    (17.2831, 0.02, None),
    (4.9423, 0.23, 1.67),
    (2.5691, 0.7686, None),  # 5
    (-7.0622, 0.22, 1.64),
    (-5.2647, 0.1533, None),
    (-11.3641, 0.2037, 1.55),
    (5.9727, 0.423, None),
    (103.5561, 0.2, 1.55),  # 10
    (-10.7152, 0.8867, None),
    (-5.9163, 0.4013, 1.64),
    (-4.3367, 0.8453, None),
    (-2.3631, 0.2654, 1.54),
    (-13.3184, 0.44, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.5, None),  # 17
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
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
