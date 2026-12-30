"""Miniature camera lens, 7 elements, 4.05 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.0, -0.049529, 0.051247, 0.020939, -0.044687, 0.026484, -0.0056218, 0.0, 0.0),
    2: (0.0, -0.13449, -0.039103, 0.29206, -0.31904, 0.16822, -0.03636, 0.0, 0.0),
    3: (0.0, 0.039612, -0.062997, -0.018279, 0.0053656, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 0.34855, -0.26521, -0.32248, 0.55572, -0.3043, 0.060285, 0.0, 0.0),
    5: (-10.6423, 0.21572, -0.52024, 0.13754, 0.45625, -0.4499, 0.12944, 0.0, 0.0),
    6: (-3.1783, -0.1735, 0.6003, -1.8691, 2.7076, -1.9362, 0.55916, 0.0, 0.0),
    7: (6.0827, 0.11676, 0.063717, 0.042195, -0.80747, 1.3272, -0.70221, 0.0, 0.0),
    8: (-99.0, 0.07169, -0.01651, 0.41793, -0.90811, 1.2, -0.80273, 0.0, 0.0),
    9: (2.6249, 0.049986, 0.11774, -0.11351, 0.20966, -0.19691, 0.068887, 0.0, 0.0),
    10: (2.5316, -0.46492, 2.1983, -5.1618, 7.2777, -5.4336, 1.6347, 0.0, 0.0),
    11: (19.0089, -0.65707, 2.6301, -6.2808, 9.1949, -7.4179, 2.7979, -0.22239, -0.080521),
    12: (0.1638, -0.031144, -0.11015, 0.57193, -1.1698, 1.3686, -0.87887, 0.28859, -0.03832),
    13: (-4.0031, -0.29394, 0.16401, -0.072986, 0.025406, -0.005819, 0.00080185, -6.0254e-05, 1.8982e-06),
    14: (-5.881, -0.13651, 0.069468, -0.027904, 0.0073157, -0.0012064, 0.00011629, -5.5032e-06, 7.764e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.8927, 0.21, 1.54),  # 1
    (2.659, 0.01, None),
    (1.882, 0.3657, 1.55),
    (189.7146, 0.01, None),
    (1.4387, 0.21, 1.67),  # 5
    (1.0905, 0.0895, None),
    (2.7594, 0.355, 1.54),
    (66.4176, 0.4312, None),
    (-1.7911, 0.2798, 1.67),
    (-2.4952, 0.01, None),  # 10
    (-4.8961, 0.4795, 1.55),
    (-2.1036, 1.0944, None),
    (3.2107, 0.4276, 1.54),
    (1.4064, 0.4121, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.4053, None),  # 16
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
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
