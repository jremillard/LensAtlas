"""Miniature camera lens, 7 elements, 4.56 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.028, -0.0083136, -0.0060185, 0.018445, -0.056704, 0.091528, -0.08762, 0.049212, -0.014844, 0.0018351),
    2: (-15.6237, -0.013611, 0.021724, -0.086773, 0.27164, -0.48488, 0.52772, -0.342, 0.11934, -0.017132),
    3: (10.1516, 0.014678, 0.01322, -0.1921, 0.65653, -1.2612, 1.4782, -1.0366, 0.3949, -0.062298),
    4: (-38.8182, -0.058627, 0.19599, -0.68905, 1.6924, -2.8333, 3.216, -2.3573, 0.99666, -0.182),
    6: (-1.1757, -0.14826, 0.17795, -0.43133, 0.99477, -1.5182, 1.5751, -1.1224, 0.4998, -0.10323),
    7: (0.1862, -0.068994, -0.044487, 0.30423, -1.001, 2.1764, -2.9555, 2.2308, -0.75454, 0.047462),
    8: (82.5048, 0.025479, -0.042924, 0.21342, -0.76668, 1.6074, -1.8207, 0.8287, 0.21967, -0.2353),
    9: (63.9041, 0.0068691, -0.099975, 0.73923, -3.17, 8.2654, -13.413, 13.262, -7.319, 1.7502),
    10: (15.8367, -0.081594, -0.081147, 0.44459, -1.7355, 4.0681, -6.2327, 5.9118, -3.184, 0.7489),
    11: (85.7466, -0.092075, 0.033238, -0.28052, 0.97251, -1.939, 2.2681, -1.5602, 0.58265, -0.089942),
    12: (8.0879, -0.045792, -0.050197, -0.080335, 0.37753, -0.75229, 0.82173, -0.52385, 0.18069, -0.025457),
    13: (0.662, 0.017189, -0.039417, 0.035134, -0.022342, 0.0069217, 1.0858e-05, -0.00044214, 6.6293e-05, -7.9366e-07),
    14: (-0.0238, -0.084531, 0.043204, -0.011955, 0.002884, -0.00058114, 8.3241e-05, -7.5586e-06, 3.868e-07, -8.4884e-09),
    15: (-0.0046, -0.10923, 0.045353, -0.015597, 0.0036774, -0.00058083, 5.8334e-05, -3.4402e-06, 1.0429e-07, -1.1822e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8467, 0.6893, 1.55),  # 1
    (7.6255, 0.0394, None),
    (7.4519, 0.3133, 1.55),
    (8.4118, 0.1016, None),
    (0.0, -0.0942, None),  # 5
    (2.8648, 0.235, 1.67),
    (2.0257, 0.1568, None),
    (9.549, 0.4178, 1.54),
    (-11.2673, 0.294, None),
    (-5.4866, 0.3575, 1.67),  # 10
    (-11.8983, 0.2279, None),
    (-7.6814, 0.5305, 1.65),
    (-3.0182, 0.7463, None),
    (-4.2376, 0.5773, 1.54),
    (3.3121, 0.3223, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.2252, None),  # 17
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
