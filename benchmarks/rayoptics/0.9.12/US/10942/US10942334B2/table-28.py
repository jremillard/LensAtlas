"""Miniature camera lens, 7 elements, 3.85 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1181, -0.01738, 0.077566, -0.28554, 0.60469, -0.81997, 0.69609, -0.36082, 0.10257, -0.01211),
    2: (-15.7506, -0.06286, 0.0089, 0.11926, -0.39342, 0.67405, -0.71367, 0.45798, -0.16266, 0.024514),
    3: (-7.0855, -0.1363, 0.17966, -0.31396, 1.153, -2.7793, 3.9676, -3.3025, 1.4884, -0.27783),
    4: (-3.9431, -0.0824, -0.00789, 0.99858, -5.1836, 16.731, -34.44, 43.488, -30.618, 9.2406),
    5: (-23.9406, -0.07933, 0.16065, -1.4462, 5.824, -14.636, 22.568, -20.366, 9.4812, -1.5474),
    6: (58.7646, -0.17268, 0.1928, -0.88212, 2.0155, -2.9087, 2.5489, -0.9493, -0.20031, 0.18613),
    7: (99.0, -0.29779, 0.5475, -1.8255, 3.8506, -5.1559, 4.2182, -1.7133, 0.039857, 0.12704),
    8: (-70.8319, -0.21558, 0.36186, -0.65395, 0.62028, -0.17674, -0.31684, 0.39401, -0.18547, 0.035077),
    9: (-99.0, -0.18084, 0.11928, 0.37779, -1.6145, 2.6698, -2.5092, 1.3608, -0.37886, 0.039035),
    10: (-99.0, -0.19847, 0.061582, 0.13811, -0.31057, 0.24267, -0.06375, -0.0052, 0.003501, -6.2e-05),
    11: (44.5735, -0.02398, -0.21877, 0.35142, -0.26565, -0.05838, 0.23261, -0.15984, 0.048651, -0.0057),
    12: (-11.9523, -0.0191, -0.04345, 0.16225, -0.22485, 0.1635, -0.06801, 0.01638, -0.00214, 0.000117),
    13: (-1.36, -0.30199, 0.31892, -0.27941, 0.20261, -0.09565, 0.027733, -0.00481, 0.000459, -1.9e-05),
    14: (-15.7329, -0.15254, 0.12322, -0.07685, 0.033295, -0.00973, 0.001812, -0.0002, 1.04e-05, -1.3e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.649, 0.6904, 1.55),  # 1
    (5.918, 0.1416, None),
    (5.6983, 0.23, 1.67),
    (3.5428, 0.2082, None),
    (14.219, 0.4622, 1.55),  # 5
    (-9.7417, 0.06, None),
    (-119.898, 0.2407, 1.67),
    (10.094, 0.1493, None),
    (-65.0945, 0.3006, 1.67),
    (-61.8179, 0.183, None),  # 10
    (10.1306, 0.4706, 1.55),
    (-1.7183, 0.3213, None),
    (-3.0241, 0.3042, 1.54),
    (1.6394, 0.2907, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.5435, None),  # 16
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
