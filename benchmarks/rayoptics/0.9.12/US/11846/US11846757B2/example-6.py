"""Miniature camera lens, 6 elements, 6.08 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.0856, -0.00168, 0.003495, -0.00712, 0.00557, -0.00206, 0.0, 0.0),
    3: (-33.5253, -0.03173, 0.13938, -0.13895, 0.060056, -0.00979, 0.0, 0.0),
    4: (99.0, -0.06231, 0.22901, -0.19422, 0.070602, -0.00882, 0.0, 0.0),
    5: (-0.1786, -0.02245, 0.18536, -0.13747, 0.16886, -0.09856, 0.0, 0.0),
    6: (-99.0, 0.055145, 0.091202, 0.12963, -0.11003, 0.047092, 0.0, 0.0),
    7: (-2.6527, 0.047672, -0.04492, 0.43584, -0.57229, 0.38165, 0.0, 0.0),
    8: (-99.0, -0.20973, -0.24979, 0.22628, 0.051911, -0.18305, 0.0, 0.0),
    9: (-22.9693, -0.08637, -0.27208, 0.43856, -0.29435, 0.080232, 0.0, 0.0),
    10: (6.2894, -0.02693, 0.10515, -0.07194, 0.020759, -0.00253, 0.0, 0.0),
    11: (-99.0, -0.03274, 0.15455, -0.09303, 0.023218, -0.00236, 0.0, 0.0),
    12: (-46.4494, -0.2544, 0.19107, -0.09674, 0.029103, -0.00418, 0.000186, 6.4266e-06),
    13: (-99.0, -0.17988, 0.097008, -0.03873, 0.008768, -0.00072, -0.00012, 2.5017e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6101, None),  # 1
    (1.5534, 0.96, 1.55),
    (-16.821, 0.05, None),
    (34.777, 0.23, 1.67),
    (3.2132, 0.4054, None),  # 5
    (-500.0, 0.2262, 1.55),
    (6.2613, 0.3454, None),
    (43.4958, 0.23, 1.55),
    (4.0924, 0.0636, None),
    (5.6757, 0.2956, 1.65),  # 10
    (-269.224, 1.4157, None),
    (-3.4343, 0.4182, 1.55),
    (1000.0, 0.2604, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3996, None),  # 15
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
