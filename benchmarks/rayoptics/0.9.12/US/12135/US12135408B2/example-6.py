"""Wide-angle lens, 6 elements, 1.87 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.093  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (68.1805, 0.0012403, -8.7272e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.0496, 0.015361, -0.0072896, 0.001874, -0.0018662, 0.0010462, -0.00023724, 1.8997e-05),
    3: (-1.7784, 0.030624, -0.034178, 0.0071144, 0.0, 0.0, 0.0, 0.0),
    4: (-0.1242, 0.081784, -0.16804, 0.7932, -2.2051, 3.6935, -3.2906, 1.2423),
    6: (-99.99, 0.033945, -0.68086, 4.4276, -16.169, 33.357, -36.33, 16.229),
    7: (1.9879, -0.093465, 0.11142, -0.1386, 0.11636, -0.05311, 0.0089465, 0.0006867),
    8: (-11.4277, -0.013441, -0.00073627, -0.00063023, 0.0015496, -0.00045745, 3.5111e-05, 7.631e-07),
    9: (-12.6958, 0.00631, -0.028234, 0.022757, -0.012361, 0.0040744, -0.00069475, 4.6929e-05),
    10: (82.6308, 0.033704, -0.040311, 0.030519, -0.014777, 0.0042258, -0.000662, 4.3489e-05),
    11: (2.6817, -0.041325, 0.033237, -0.015755, 0.0064782, -0.0016616, 0.00021624, -1.0902e-05),
    12: (-5.8055, -0.01581, 0.00043852, 0.00067938, -0.00019894, 2.9923e-05, -2.2609e-06, 6.7124e-08),
    13: (-0.2747, -0.052796, 0.0086321, -0.0012122, 9.754e-05, -3.3834e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (47.3234, 1.1734, 1.53),  # 1
    (1.581, 0.9888, None),
    (2.0233, 0.4737, 1.62),
    (1.6177, 0.6029, None),
    (0.0, 0.0617, None),  # 5
    (1114.586, 1.0743, 1.53),
    (-2.3427, 0.4482, None),
    (2.2302, 0.6251, 1.53),
    (2.7575, 0.2973, None),
    (38.5043, 0.9457, 1.53),  # 10
    (-4.7855, 0.3561, None),
    (2.0204, 1.3708, 1.53),
    (2.8214, 0.5905, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.7725, None),  # 15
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
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
print(json.dumps(out))
