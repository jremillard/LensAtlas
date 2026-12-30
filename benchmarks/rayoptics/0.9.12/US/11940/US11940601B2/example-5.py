"""Wide-angle lens, 7 elements, 1.63 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.081  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.0092455, -0.00042726, 1.2424e-05, -1.2436e-07, 0.0, 0.0, 0.0),
    2: (-2.5296, 0.0074171, 0.00059192, 0.00021472, 0.0, 0.0, 0.0, 0.0),
    3: (-0.3074, 0.021867, -0.023073, 0.0041783, -0.00024493, 0.0, 0.0, 0.0),
    4: (-0.3056, 0.060656, -0.0088396, -0.027434, 0.0062037, 0.0, 0.0, 0.0),
    7: (-116.8603, 0.35705, -2.1827, -0.13342, 51.454, -313.19, 791.24, -793.25),
    8: (4.6953, -2.0007, 12.949, -57.566, 168.75, -307.71, 306.3, -122.17),
    9: (25.9201, -1.5014, 9.8808, -39.492, 105.15, -165.83, 126.48, -21.007),
    10: (-292508180.991, 0.20842, -0.8116, 2.433, -4.1236, 4.9232, -4.4588, 2.1088),
    11: (-55.7896, 0.14314, -0.74937, 0.86965, -0.29651, 0.0, 0.0, 0.0),
    12: (6.9164, -0.16345, 0.37055, -0.46355, 0.0082606, 0.61551, -0.54291, 0.21657),
    13: (-32.8482, -0.53281, 0.070126, 0.9392, -1.7969, 1.5185, -0.59527, 0.088217),
    14: (-0.5635, -0.76585, 0.80403, -0.71494, 0.43126, -0.16901, 0.038026, -0.0037504),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.8246, 0.5594, 1.54),  # 1
    (4.6715, 0.8841, None),
    (3.0948, 0.4826, 1.54),
    (1.2965, 0.9302, None),
    (2.6202, 0.659, 1.73),  # 5
    (81.2512, 0.5398, None),
    (2.9314, 0.634, 1.55),
    (-1.7694, 0.025, None),
    (-3.6954, 0.2804, 1.68),
    (2132.7484, 0.0861, None),  # 10
    (21.7007, 0.5189, 1.55),
    (-2.9277, 0.3851, None),
    (2.591, 0.4886, 1.54),
    (1.1133, 0.1768, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.64, None),  # 16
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
