"""Miniature camera lens, 6 elements, 6.18 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.4739, -0.001088, -0.050415, 0.15179, -0.27399, 0.29716, -0.19702, 0.077966, -0.016903, 0.0015458),
    3: (-99.0, -0.0086087, 0.023644, -0.018554, -0.071157, 0.18757, -0.19763, 0.10846, -0.030584, 0.0035105),
    4: (-19.4454, -0.089603, 0.2447, -0.70554, 1.1578, -1.1275, 0.64869, -0.20714, 0.030582, -0.0010203),
    5: (-4.0008, -0.07866, 0.5668, -1.9076, 3.7283, -4.5748, 3.5772, -1.7373, 0.48054, -0.058171),
    6: (-2.3087, -0.03827, 0.23867, -0.70647, 1.1953, -1.2488, 0.81683, -0.32399, 0.070937, -0.0065595),
    7: (-53.7786, 0.0053261, -0.031448, -0.047344, 0.16207, -0.24763, 0.23333, -0.13566, 0.043401, -0.0057373),
    8: (5.871, 0.12873, 0.033551, -1.3183, 3.5326, -6.2833, 7.1735, -4.9138, 1.8436, -0.29086),
    9: (-15.3674, 0.31946, -0.54536, 0.62154, -1.4441, 1.9908, -1.1748, 0.13341, 0.13688, -0.042033),
    10: (14.3807, 0.44052, -1.4795, 3.7274, -7.207, 8.9857, -6.8366, 3.0554, -0.73517, 0.07334),
    11: (-99.0, -0.28422, 0.2827, -0.0052358, -0.6199, 0.95101, -0.69533, 0.27895, -0.059426, 0.0053211),
    12: (-4.3542, -0.26324, 0.30626, 0.27772, -0.99551, 1.0831, -0.62162, 0.20207, -0.03528, 0.0025796),
    13: (-99.0, -0.15201, 0.22908, -0.13993, 0.0054693, 0.038426, -0.021096, 0.0051117, -0.00060564, 2.8574e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1, None),  # 1
    (2.1009, 0.6982, 1.53),
    (229.8968, 0.2152, None),
    (2.6039, 0.2, 1.61),
    (1.2572, 0.134, None),  # 5
    (2.1977, 0.7938, 1.53),
    (4.9777, 1.3011, None),
    (-3.1604, 0.2281, 1.53),
    (-1.4922, 0.05, None),
    (-5.0556, 0.405, 1.61),  # 10
    (87.5545, 0.1613, None),
    (-2.5182, 0.2, 1.53),
    (-13.5908, 0.4777, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.9256, None),  # 15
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
