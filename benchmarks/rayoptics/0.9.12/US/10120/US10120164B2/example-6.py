"""Miniature camera lens, 5 elements, 5.04 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.2492, 0.010204, -0.0018084, -0.0025169, -0.011229, -0.0054588, -0.018856, -0.010701),
    2: (-17.1746, -0.019186, 0.095127, -0.12991, 0.041485, -0.011564, 0.028741, -0.026093),
    3: (-37.5099, 0.071485, 0.19485, -0.22473, 0.10552, 0.15941, -0.064055, -0.018828),
    4: (4.6068, 0.22907, -0.016428, 1.3331, -3.2953, 4.8237, -0.091326, 2.0156),
    5: (-194.4062, -0.22992, 0.051879, -0.28252, 0.66241, 1.1281, -2.0786, -1.0094),
    6: (15.3321, -0.087497, -0.44003, 1.615, -2.171, 1.3887, -0.48614, -0.32812),
    7: (-29.7108, 0.2326, -0.72424, 1.4967, -1.6083, 0.34629, 0.39133, -0.59058),
    8: (-16.3712, 0.30331, -0.065892, -0.80389, 2.1192, -2.7328, 1.8197, -0.51293),
    9: (1.2761, -0.20304, 0.19286, -0.12592, 0.047775, -0.0091247, 0.00060838, 2.3787e-05),
    10: (-250.8044, -0.15138, 0.10213, -0.052332, 0.014883, -0.0023051, 0.0001507, -5.4138e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.2222, 0.716, 1.54),  # 1
    (-7.5741, 0.0872, None),
    (-3.7426, 0.2436, 1.64),
    (3.163, 0.3008, None),
    (-13.4542, 0.363, 1.64),  # 5
    (-3.2828, 0.03, None),
    (-3.625, 0.2364, 1.54),
    (392.9519, 1.3221, None),
    (-6.7976, 0.3469, 1.54),
    (6.9564, 0.5614, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.2128, None),  # 12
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
print(json.dumps(out))
