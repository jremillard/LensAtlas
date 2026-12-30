"""Miniature camera lens, 6 elements, 4.23 mm, f/1.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-9.0135, 0.1867, -0.1603, 0.16667, -0.14876, 0.13836, -0.12728, 0.086078, -0.03335, 0.005334),
    3: (36.3432, -0.07109, 0.067134, 0.080757, -0.44187, 0.79798, -0.80171, 0.45695, -0.1337, 0.014734),
    4: (0.6387, -0.08854, 0.18407, -0.35586, 0.8017, -1.4487, 1.7282, -1.2591, 0.5096, -0.08756),
    5: (-20.2735, 0.022025, 0.024783, 0.00995, 0.088048, -0.56023, 1.165, -1.1796, 0.59466, -0.1177),
    6: (99.0, -0.06834, 0.07229, -0.44155, 1.2418, -2.269, 2.5739, -1.7351, 0.61826, -0.08502),
    7: (99.0, -0.09484, 0.051826, -0.03646, -0.15248, 0.39839, -0.48071, 0.33045, -0.12477, 0.020263),
    8: (-58.6105, -0.11772, 0.002006, 0.007883, 0.12119, -0.29399, 0.29993, -0.15875, 0.042969, -0.00473),
    9: (-26.7672, -0.05067, -0.11568, 0.25001, -0.2669, 0.17411, -0.0705, 0.017186, -0.0023, 0.00013),
    10: (-99.0, -0.01758, -0.04535, 0.055746, -0.03011, 0.009663, -0.002, 0.000272, -2.3e-05, 9.02e-07),
    11: (-5.8674, -0.1024, 0.071429, -0.04379, 0.016848, -0.00207, -0.00055, 0.000214, -2.6e-05, 1.15e-06),
    12: (-1.9703, -0.11273, 0.049026, -0.01446, 0.003499, -0.00061, 6.85e-05, -4.8e-06, 1.84e-07, -3.1e-09),
    13: (-8.0217, -0.06225, 0.025099, -0.00728, 0.001422, -0.00019, 1.62e-05, -8.6e-07, 2.53e-08, -3.2e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4753, None),  # 1
    (1.8151, 0.7048, 1.55),
    (8.6785, 0.0488, None),
    (8.2802, 0.2388, 1.67),
    (3.9815, 0.5012, None),  # 5
    (-36656.4, 0.3734, 1.65),
    (-506.679, 0.25, None),
    (3.5374, 0.235, 1.67),
    (2.5386, 0.174, None),
    (93.5442, 1.0132, 1.55),  # 10
    (-1.5653, 0.7026, None),
    (-6.3987, 0.3453, 1.54),
    (1.8122, 0.3464, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3064, None),  # 15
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
