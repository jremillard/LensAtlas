"""Miniature camera lens, 8 elements, 4.53 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0357, 0.0016557, -0.0050172, 0.0077069, -0.0051626, -0.00018146, 0.0025915, -0.0016518, 0.0004355, -4.4491e-05),
    2: (-91.4745, -0.025242, 0.056396, -0.073193, 0.064458, -0.037338, 0.012673, -0.0019764, -1.7292e-05, 2.9259e-05),
    3: (-3.5211, -0.10742, 0.03537, 0.13863, -0.44694, 0.70819, -0.66412, 0.37174, -0.11396, 0.014626),
    4: (-1.7432, -0.077686, -0.076912, 0.71313, -2.5054, 5.4162, -7.3706, 6.1698, -2.8998, 0.58882),
    6: (-67.5156, 0.0088163, -0.31414, 1.4553, -4.5711, 9.1323, -11.678, 9.2644, -4.1494, 0.8035),
    7: (24.2953, 0.061963, -0.73755, 2.4491, -5.396, 8.0833, -8.1154, 5.2365, -1.963, 0.32527),
    8: (99.0, 0.1919, -1.37, 3.8043, -6.9978, 8.5434, -6.7526, 3.293, -0.88923, 0.1005),
    9: (-99.0, 0.30488, -1.421, 3.3404, -5.1854, 5.304, -3.5561, 1.5116, -0.37102, 0.040716),
    10: (-47.0977, 0.22936, -0.93914, 2.0523, -2.735, 2.3284, -1.2822, 0.44561, -0.089292, 0.0078896),
    11: (-41.8007, 0.0025079, -0.17085, 0.26937, -0.17098, 0.028052, 0.028899, -0.020139, 0.0053378, -0.00055073),
    12: (95.789, 0.041721, -0.090748, 0.067547, -0.014451, -0.04697, 0.058655, -0.0307, 0.0077076, -0.00075212),
    13: (-9.4334, 0.075801, -0.2219, 0.32395, -0.31324, 0.18791, -0.068217, 0.014614, -0.0017016, 8.3043e-05),
    14: (2.2305, 0.22884, -0.47883, 0.53246, -0.42671, 0.22333, -0.071797, 0.013668, -0.0014159, 6.15e-05),
    15: (3.4429, 0.27393, -0.36058, 0.26468, -0.13873, 0.05181, -0.013085, 0.002086, -0.00018751, 7.2116e-06),
    16: (1.5041, 0.015869, -0.096282, 0.096402, -0.047833, 0.014079, -0.0025573, 0.00028149, -1.7221e-05, 4.4888e-07),
    17: (-14.1874, -0.075506, 0.023718, -0.003488, 0.00028983, -0.00010842, 3.8121e-05, -6.0731e-06, 4.5941e-07, -1.3684e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.1547, 0.86, 1.55),  # 1
    (15.2165, 0.1, None),
    (2.6218, 0.1928, 1.67),
    (1.8254, 0.2394, None),
    (0.0, 0.1675, None),  # 5
    (-52.2716, 0.3705, 1.55),
    (-5.9325, 0.1008, None),
    (-1675.4103, 0.2033, 1.67),
    (-25.6096, 0.1031, None),
    (-13.2488, 0.2595, 1.55),  # 10
    (-17.5501, 0.4983, None),
    (-16.1541, 0.4427, 1.67),
    (-2.1095, 0.0953, None),
    (-4.8375, 0.35, 1.55),
    (-5.4532, 0.1667, None),  # 15
    (-5.3784, 0.4, 1.67),
    (2.2762, 0.95, None),  # 17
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
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[15]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
