"""Miniature camera lens, 6 elements, 5.54 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.0024, -0.0014139, 0.008784, -0.01829, 0.024141, -0.020119, 0.010584, -0.0034257, 0.00062171, -4.9195e-05),
    3: (-72.7529, -0.019943, 0.020585, -0.016333, 0.018226, -0.020826, 0.015608, -0.0069331, 0.0016662, -0.00016741),
    4: (-25.6377, -0.0604, 0.056714, -0.024693, 0.02033, -0.032454, 0.032096, -0.017141, 0.0047605, -0.00054138),
    5: (-2.3898, -0.042915, 0.056159, -0.055618, 0.11429, -0.17688, 0.16514, -0.089432, 0.026077, -0.0031345),
    6: (-97.2809, -0.033966, 0.018224, -0.048413, 0.071349, -0.076087, 0.052971, -0.022981, 0.005477, -0.00052917),
    7: (99.0, -0.058782, 0.026178, -0.06467, 0.092241, -0.09563, 0.064647, -0.026645, 0.0060816, -0.00059043),
    8: (97.5351, -0.072733, 0.031488, -0.064123, 0.095371, -0.098226, 0.064659, -0.025463, 0.0054964, -0.00050263),
    9: (99.0, -0.059897, 0.033743, -0.04324, 0.041936, -0.026579, 0.010873, -0.0027505, 0.00038949, -2.3436e-05),
    10: (99.0, -0.029939, 0.0081716, -0.010727, 0.0076811, -0.0041637, 0.0016185, -0.00039947, 5.4108e-05, -3.0024e-06),
    11: (-5.0425, -0.036162, 0.015609, -0.0075175, 0.0020716, -0.00038593, 0.00010098, -2.2459e-05, 2.478e-06, -1.022e-07),
    12: (-3.9996, -0.046436, 0.017751, -0.0082615, 0.0029473, -0.00060149, 7.1757e-05, -5.0337e-06, 1.9385e-07, -3.1795e-09),
    13: (-12.4188, -0.03196, 0.010861, -0.0032261, 0.00069123, -0.00010411, 0.0, -6.842e-07, 2.5284e-08, -4.0245e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.7101, None),  # 1
    (2.1817, 0.9764, 1.55),
    (8.934, 0.1417, None),
    (6.5935, 0.2622, 1.67),
    (3.7323, 0.3904, None),  # 5
    (17.2329, 0.5441, 1.54),
    (-124.253, 0.2136, None),
    (-16.2726, 0.6222, 1.67),
    (-48.9287, 0.4672, None),
    (108.1168, 0.9133, 1.55),  # 10
    (-1.686, 0.3581, None),
    (-3.1414, 0.5402, 1.54),
    (2.2726, 0.2861, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.8045, None),  # 15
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
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
