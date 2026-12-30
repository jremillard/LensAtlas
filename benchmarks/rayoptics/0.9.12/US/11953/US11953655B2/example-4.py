"""Miniature camera lens, 7 elements, 4.09 mm, f/1.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0877, -0.0053102, 0.017528, -0.048682, 0.076978, -0.074535, 0.044455, -0.015945, 0.0031547, -0.00026472),
    2: (-4.8226, -0.044059, 0.19041, -0.32743, 0.33137, -0.2129, 0.08642, -0.021087, 0.0027333, -0.00013489),
    3: (0.2097, -0.14315, 0.39981, -0.66793, 0.68138, -0.44461, 0.17897, -0.040149, 0.0037472, 3.1448e-05),
    4: (0.0379, -0.11346, 0.18867, -0.21618, 0.062615, 0.14496, -0.20762, 0.12361, -0.037099, 0.0046834),
    5: (0.9062, -0.020179, 0.062145, -0.084447, 0.12045, -0.11573, 0.085228, -0.042806, 0.011968, -0.0012944),
    6: (24.9498, -0.013424, -0.011936, 0.073242, -0.17024, 0.27236, -0.26313, 0.15419, -0.048667, 0.0065365),
    7: (3.2231, -0.051672, -0.026747, 0.03468, -0.17848, 0.40058, -0.49882, 0.35832, -0.13861, 0.022309),
    8: (18.7171, -0.11689, 0.058124, -0.011568, -0.18406, 0.31054, -0.24824, 0.11358, -0.029138, 0.0032773),
    9: (-62.9007, -0.0045099, -0.33359, 0.8466, -1.1858, 0.97145, -0.48181, 0.14427, -0.024443, 0.0018346),
    10: (-37.9448, 0.0024179, -0.35474, 0.75035, -0.87049, 0.60324, -0.25472, 0.064317, -0.0089369, 0.00052602),
    11: (-34.9133, 0.069601, -0.21241, 0.25618, -0.19325, 0.092978, -0.028148, 0.0049392, -0.00042186, 1.0802e-05),
    12: (-9.7368, 0.05888, -0.054917, -0.015179, 0.058091, -0.041132, 0.014282, -0.0027188, 0.0002726, -1.128e-05),
    13: (-32.1865, -0.12335, -0.026572, 0.054474, -0.022129, 0.0045119, -0.00051122, 3.0408e-05, -6.9573e-07, -4.0362e-09),
    14: (-0.4682, -0.19834, 0.090786, -0.032955, 0.0082859, -0.0013137, 9.62e-05, 2.8534e-06, -9.0607e-07, 3.9955e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.3619, 0.7295, 1.81),  # 1
    (6.828, 0.04, None),
    (3.4063, 0.24, 1.67),
    (1.7766, 0.1771, None),
    (3.7486, 0.4758, 1.55),  # 5
    (16.4707, 0.3774, None),
    (-40.7203, 0.4097, 1.55),
    (101.2594, 0.1754, None),
    (3.0146, 0.2511, 1.67),
    (2.6421, 0.2286, None),  # 10
    (5.5106, 0.5617, 1.55),
    (-2.1779, 0.3716, None),
    (-4.5281, 0.3042, 1.54),
    (2.3186, 0.3689, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.4, None),  # 16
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
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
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
print(json.dumps(out))
