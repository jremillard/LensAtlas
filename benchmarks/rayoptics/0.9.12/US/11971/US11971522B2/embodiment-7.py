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
    2: (0.4918, -0.0011674, -0.051337, 0.18088, -0.38076, 0.49266, -0.39992, 0.19858, -0.055079, 0.0065219),
    3: (-76.775, -0.011072, 0.057466, -0.17319, 0.27329, -0.25576, 0.14809, -0.050768, 0.008642, -0.00039431),
    4: (-99.0, -0.098576, 0.53124, -2.1092, 4.5149, -5.8731, 4.8517, -2.5088, 0.74405, -0.096638),
    5: (-4.5001, -0.14637, 1.2251, -4.3874, 8.5402, -10.081, 7.5945, -3.704, 1.1097, -0.1581),
    6: (-2.1775, -0.10722, 0.75272, -2.1517, 3.1222, -2.2496, 0.50607, 0.26054, -0.1496, 0.016012),
    7: (-55.1671, -0.014791, 0.00071389, 0.024393, -0.20195, 0.49662, -0.6486, 0.47641, -0.18604, 0.029993),
    8: (6.6958, 0.12893, -0.52903, 1.5612, -5.1936, 12.369, -18.603, 16.288, -7.5398, 1.4267),
    9: (-16.8144, 0.38108, -0.66922, -1.5632, 8.1157, -14.603, 14.023, -7.6095, 2.2069, -0.26706),
    10: (16.0259, 0.49741, -1.0009, -0.15428, 3.5366, -6.4223, 5.8538, -2.986, 0.80639, -0.089253),
    11: (-88.9138, -0.54005, 1.8928, -4.2329, 5.9661, -5.6951, 3.6839, -1.5253, 0.35803, -0.035638),
    12: (-6.751, -0.52596, 2.0029, -3.7023, 4.1142, -2.9723, 1.4219, -0.43413, 0.076278, -0.0058465),
    13: (99.0, -0.14191, 0.49128, -1.0109, 1.24, -0.97473, 0.4925, -0.15417, 0.027244, -0.0020814),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1, None),  # 1
    (2.0903, 0.8051, 1.53),
    (-7.3319, 0.2601, None),
    (-1144.6615, 0.2, 1.61),
    (2.1186, 0.0845, None),  # 5
    (2.9131, 0.7584, 1.53),
    (5.5995, 1.3054, None),
    (-3.3793, 0.2274, 1.53),
    (-1.542, 0.05, None),
    (-5.5238, 0.3431, 1.61),  # 10
    (-4.7759, 0.1097, None),
    (-1.9117, 0.2, 1.53),
    (70.548, 0.4993, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.9471, None),  # 15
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
