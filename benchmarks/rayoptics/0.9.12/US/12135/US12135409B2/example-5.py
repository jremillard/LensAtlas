"""Miniature camera lens, 7 elements, 3.48 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.016558, -0.020581, 0.026988, -0.15386, 0.21289, -0.13173, -0.036233, 0.04529, 0.0),
    2: (0.0, -0.25537, 0.13449, 0.9119, -3.3002, 5.1104, -3.9754, 1.2478, 0.0, 0.0),
    3: (0.0, -0.27367, 0.10663, 1.4115, -4.802, 7.6023, -6.0978, 1.9662, 0.0, 0.0),
    4: (0.0, -0.053238, -0.04778, 0.64623, -2.5485, 7.3837, -19.299, 36.014, -36.565, 14.665),
    5: (0.0, 0.068617, -0.10301, 0.46182, -1.7851, 7.1576, -21.572, 40.94, -40.29, 15.538),
    6: (0.0, 0.011521, 0.011284, 0.26502, -2.2627, 10.348, -25.393, 35.803, -26.843, 8.7176),
    7: (-99.0, -0.13838, -0.0017725, -1.2358, 7.1892, -26.228, 59.226, -82.014, 63.032, -20.381),
    8: (99.0, -0.14073, 0.19299, -1.9149, 7.3283, -17.838, 27.549, -26.204, 13.97, -3.1555),
    9: (13.1285, -0.081443, 0.020314, -0.28971, 0.93026, -2.3724, 3.5046, -3.0507, 1.4397, -0.27685),
    10: (-28.612, -0.073445, -0.16968, 0.56067, -0.86376, 0.74482, -0.38659, 0.12162, -0.021511, 0.0016438),
    11: (-75.7212, 0.17032, -0.78619, 0.8088, -0.51304, 0.27604, -0.1264, 0.039575, -0.006873, 0.00049065),
    12: (0.6491, 0.50264, -1.0136, 0.95232, -0.55865, 0.22664, -0.064828, 0.012526, -0.0014604, 7.7045e-05),
    13: (-1.3689, 0.16257, -0.15473, 0.086261, -0.026088, 0.0041099, -0.00021401, -2.8282e-05, 4.7232e-06, -2.0186e-07),
    14: (-66.1784, -0.11327, 0.13012, -0.087985, 0.033577, -0.0077965, 0.0011027, -8.9033e-05, 3.4985e-06, -4.1693e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4193, 0.5597, 1.55),  # 1
    (3.9503, 0.03, None),
    (3.5357, 0.23, 1.67),
    (2.2771, 0.0667, None),
    (3.8651, 0.3754, 1.55),  # 5
    (483.8513, 0.2304, None),
    (-30.3711, 0.2641, 1.65),
    (-25.3764, 0.2465, None),
    (10.3706, 0.3258, 1.64),
    (6.7963, 0.2305, None),  # 10
    (3.8634, 0.4426, 1.55),
    (-3.6864, 0.2298, None),
    (-1.4948, 0.2, 1.55),
    (2.3656, 0.1484, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.29, None),  # 16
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
print(json.dumps(out))
