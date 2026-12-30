"""Miniature camera lens, 6 elements, 1.02 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.051  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.0, 0.076428, -0.05991, 0.034612, -0.0139, 0.003816, -0.00068, 7.04e-05, -3.2e-06),
    2: (-0.3795, 0.56381, -1.0786, -0.37964, 3.4466, -4.408, 1.7465, 0.0, 0.0),
    3: (0.2138, -0.04918, 0.69162, -4.42, 21.239, -32.053, 0.0, 0.0, 0.0),
    4: (6.6372, 0.28284, 0.34887, 4.6342, -7.9692, 51.564, 0.0, 0.0, 0.0),
    6: (9.3748, -0.06841, -0.27907, -0.04479, -7.0481, 0.0, 0.0, 0.0, 0.0),
    7: (1.6145, -0.02071, 0.003304, 0.0475, -0.24034, 0.30599, 0.24885, -0.82666, 0.47055),
    8: (5.1264, -0.07117, -0.22354, 1.2634, -3.3628, 5.1862, -4.8404, 2.5271, -0.55642),
    9: (0.0, -0.02574, -0.34577, 1.1467, -1.9234, 1.962, -1.2139, 0.41831, -0.06152),
    10: (-71.1483, 0.037059, -0.32172, 0.67775, -0.85848, 0.70967, -0.36305, 0.10344, -0.01259),
    11: (0.309, -0.19026, 0.47733, -0.7993, 0.89298, -0.64741, 0.29131, -0.07228, 0.007435),
    12: (-3.3479, -0.10664, -0.00055, 0.011218, 0.000553, -0.00309, 0.001267, -0.00021, 1.36e-05),
    13: (-2.3649, -0.1261, 0.059629, -0.01955, 0.003975, -0.00044, 1.84e-05, 8.93e-07, -8.4e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (48.9181, 0.1717, 1.55),  # 1
    (0.9828, 0.4709, None),
    (0.9552, 0.1926, 1.62),
    (1.3329, 0.2959, None),
    (0.0, 0.0348, None),  # 5
    (2.3896, 0.3752, 1.55),
    (-1.0077, 0.2202, None),
    (-2.053, 0.141, 1.68),
    (5.1618, 0.0419, None),
    (4.1621, 0.5219, 1.55),  # 10
    (-1.2053, 0.213, None),
    (0.5118, 0.2234, 1.64),
    (0.4359, 0.2481, None),
    (0.0, 0.066, 1.52),
    (0.0, 0.3474, None),  # 15
]


def build(table, distance=1e10):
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
print(json.dumps(out))
