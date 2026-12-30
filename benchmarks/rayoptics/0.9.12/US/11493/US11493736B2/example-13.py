"""Miniature camera lens, 7 elements, 4.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.8749, 0.06061, -0.077787, 9.3901e-05, 0.00036553, 0.00053561, 0.0),
    3: (-1.2119, -0.021747, -0.04332, -0.042909, 0.019552, 0.0, 0.0),
    4: (-0.0099, 0.00077501, -0.00064856, -0.0010179, -0.00027471, -0.00027522, 0.0),
    5: (74.0655, -0.029914, 0.037839, 2.0532e-05, -0.00022862, -0.00036972, 0.0),
    6: (-95.173, -0.00070942, -0.0057049, 0.00046404, 0.00048621, 0.00039609, 0.0),
    7: (-0.0865, -0.0011848, 0.00014556, 0.0018182, 0.0012547, 0.00018856, 0.0),
    8: (7.1263, -0.008031, -0.032471, 0.025287, -0.0055147, 0.0, 0.0),
    9: (-99.0, -0.025879, 0.018108, -0.040068, 0.031833, 0.0, 0.0),
    10: (27.6074, -0.16634, 0.10434, -0.071304, 0.0080478, 0.0, 0.0),
    11: (42.4454, -0.14265, 0.090336, -0.052573, 0.010677, 0.0, 0.0),
    12: (97.692, -0.022323, -0.028767, 0.0093677, -0.013919, 0.0059163, -0.00047516),
    13: (-5.5096, 0.034779, -0.012289, -0.012979, 0.0069942, -0.0012191, 7.2427e-05),
    14: (-34.6363, -0.091687, 0.018182, 0.0014639, -0.0008206, 9.4541e-05, -3.7215e-06),
    15: (83.9194, 0.017614, -0.050912, 0.02106, -0.0040347, 0.00037079, -1.3159e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1777, None),  # 1
    (1.7164, 0.2948, 1.54),
    (1.6023, 0.1578, None),
    (1.8864, 0.5471, 1.55),
    (-10.1421, 0.1231, None),  # 5
    (6.1582, 0.2239, 1.67),
    (2.7043, 0.2098, None),
    (6.6595, 0.2239, 1.54),
    (7.4554, 0.3795, None),
    (6.9921, 0.3984, 1.67),  # 10
    (13.0097, 0.2472, None),
    (-16.3397, 0.6423, 1.55),
    (-6.1384, 0.5392, None),
    (-3.0319, 0.4336, 1.54),
    (27.6698, 0.0695, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.4043, None),  # 17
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
