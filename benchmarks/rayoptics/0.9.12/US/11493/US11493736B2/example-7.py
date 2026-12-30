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
    1: (0.0, -0.024951, -0.0069372, 0.072952, -0.070714, 0.033132, -0.0062855, 0.0, 0.0),
    2: (0.0, -0.078811, -0.18343, 0.43925, -0.39641, 0.18564, -0.036739, 0.0, 0.0),
    3: (0.0, 0.023533, -0.076683, 0.025708, -0.0079655, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 0.28908, -0.17118, -0.2803, 0.40182, -0.19751, 0.035373, 0.0, 0.0),
    5: (-9.522, 0.14108, -0.22455, -0.20514, 0.50875, -0.3191, 0.068025, 0.0, 0.0),
    6: (-3.2019, -0.1692, 0.47177, -1.2502, 1.5173, -0.88233, 0.20258, 0.0, 0.0),
    7: (5.2583, 0.057648, 0.072904, -0.099908, -0.043899, 0.17303, -0.095362, 0.0, 0.0),
    8: (99.0, 0.045527, -0.00337, 0.21509, -0.25049, 0.18209, -0.11, 0.0, 0.0),
    9: (2.2125, 0.029142, 0.10939, 0.024966, -0.092292, 0.014889, 0.021988, 0.0, 0.0),
    10: (2.1315, -0.26838, 0.9614, -1.4538, 1.4373, -0.82212, 0.20133, 0.0, 0.0),
    11: (22.2472, -0.41363, 1.1141, -1.7682, 1.6809, -0.68594, -0.12564, 0.20866, -0.052465),
    12: (0.494, -0.061424, 0.055901, -0.062183, 0.11496, -0.145, 0.10755, -0.039147, 0.0053499),
    13: (-4.7345, -0.31227, 0.16885, -0.065908, 0.019121, -0.0036027, 0.00039981, -2.3047e-05, 4.9998e-07),
    14: (-4.8131, -0.14606, 0.075124, -0.028411, 0.0071422, -0.0011608, 0.00011503, -6.0891e-06, 1.2441e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.8118, 0.2206, 1.54),  # 1
    (2.3645, 0.01, None),
    (1.9942, 0.3686, 1.55),
    (-694.4498, 0.01, None),
    (1.5589, 0.21, 1.67),  # 5
    (1.1578, 0.0922, None),
    (3.0426, 0.3649, 1.54),
    (-208.968, 0.4864, None),
    (-1.8936, 0.2501, 1.67),
    (-2.5199, 0.0301, None),  # 10
    (-5.6445, 0.694, 1.55),
    (-2.1731, 1.0049, None),
    (2.4363, 0.4393, 1.54),
    (1.2161, 0.4536, None),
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
