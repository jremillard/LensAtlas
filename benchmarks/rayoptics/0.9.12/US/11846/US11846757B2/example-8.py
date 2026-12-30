"""Miniature camera lens, 6 elements, 6.07 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.1018, -0.0029, 0.003882, -0.00847, 0.007129, -0.00276, 0.0, 0.0),
    3: (-2.2081, -0.04411, 0.14978, -0.13843, 0.052814, -0.00658, 0.0, 0.0),
    4: (33.0541, -0.06658, 0.24646, -0.21101, 0.078822, -0.00878, 0.0, 0.0),
    5: (-99.0, -0.00917, 0.16279, -0.05754, 0.019613, -0.02341, 0.0, 0.0),
    6: (99.0, 0.059172, 0.12279, 0.030312, -0.00768, -0.0013, 0.0, 0.0),
    7: (-1.8769, 0.043782, 0.029529, 0.25409, -0.41034, 0.4114, 0.0, 0.0),
    8: (-86.2724, -0.27803, -0.02281, -0.19021, 0.5078, -0.39446, 0.0, 0.0),
    9: (-36.3707, -0.18946, -0.04836, 0.19584, -0.1392, 0.036491, 0.0, 0.0),
    10: (31.0978, -0.03165, 0.16497, -0.13188, 0.042449, -0.00518, 0.0, 0.0),
    11: (-99.0, -0.00509, 0.14391, -0.09917, 0.026071, -0.00257, 0.0, 0.0),
    12: (-49.5213, -0.24153, 0.21242, -0.14669, 0.064479, -0.01578, 0.002004, -0.00010395),
    13: (99.0, -0.16871, 0.10139, -0.05007, 0.01315, -0.00114, -0.00019, 3.5425e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.563, None),  # 1
    (1.6117, 0.96, 1.55),
    (-8.777, 0.0627, None),
    (-8.1833, 0.2735, 1.67),
    (-200.0, 0.1577, None),  # 5
    (14.1177, 0.2378, 1.55),
    (2.0597, 0.4526, None),
    (14.7098, 0.23, 1.55),
    (5.3646, 0.1346, None),
    (11.6551, 0.2208, 1.65),  # 10
    (-63.9632, 1.3601, None),
    (-3.4674, 0.5501, 1.55),
    (500.0, 0.2602, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3998, None),  # 15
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
