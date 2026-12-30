"""Miniature camera lens, 6 elements, 5.98 mm, f/2.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.3093, 0.012605, -0.028264, 0.10008, -0.1816, 0.20503, -0.1444, 0.061876, -0.014626, 0.0014107),
    3: (24.2699, -0.018932, 0.17738, -0.43269, 0.74508, -0.92049, 0.76689, -0.40497, 0.12177, -0.015773),
    4: (-38.4612, -0.10321, 0.36259, -0.69812, 0.93336, -0.88945, 0.58968, -0.25627, 0.066203, -0.0077527),
    5: (-67.88, 0.016332, 0.14877, -0.72038, 2.2319, -4.5368, 5.7573, -4.3654, 1.8033, -0.31263),
    6: (-17.8578, -0.10978, 0.27787, -2.0302, 9.7798, -32.652, 67.294, -83.197, 56.435, -16.1),
    7: (-68.0373, -0.52142, 2.6433, -9.3667, 24.395, -45.905, 59.29, -50.081, 24.935, -5.5056),
    8: (-61.3208, -0.40341, 1.5452, -4.092, 7.6572, -8.812, 5.5233, -1.9024, 0.66167, -0.24139),
    9: (-11.3562, -0.26119, 0.64001, -1.4105, 2.7404, -3.5803, 3.1338, -1.8753, 0.70967, -0.12562),
    10: (0.0, -0.0037498, -0.049764, 0.14342, -0.27263, 0.3362, -0.24234, 0.099212, -0.02147, 0.0019118),
    11: (0.0, 0.011265, -0.014595, 0.029654, -0.051314, 0.050188, -0.027245, 0.0081482, -0.0012492, 7.5759e-05),
    12: (1.4137, -0.084475, 0.054352, -0.0086947, -0.013379, 0.012146, -0.0051036, 0.0012002, -0.00014958, 7.6512e-06),
    13: (0.0, -0.12829, 0.092309, -0.071005, 0.045744, -0.021661, 0.0069018, -0.0013861, 0.00015687, -7.498e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6412, None),  # 1
    (1.5526, 1.1387, 1.55),
    (-10.9288, 0.1085, None),
    (-8.2425, 0.2407, 1.67),
    (4.0571, 0.5989, None),  # 5
    (-5.5567, 0.288, 1.67),
    (-2.5967, 0.0673, None),
    (-4.5855, 0.24, 1.55),
    (5.9993, 0.6222, None),
    (-7.6167, 0.2939, 1.55),  # 10
    (-17.2742, 0.6039, None),
    (-12.3734, 0.5148, 1.64),
    (18.5105, 0.0656, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.5474, None),  # 15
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
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
