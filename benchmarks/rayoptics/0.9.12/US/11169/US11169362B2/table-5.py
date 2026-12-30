"""Miniature camera lens, 7 elements, 4.12 mm, f/1.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.869, -0.043347, 0.01891, -0.10709, 0.22944, -0.34193, 0.32054, -0.17552, 0.051287, -0.0061944),
    2: (-7.9766, 0.034283, -0.27133, 0.3047, -0.043235, -0.2362, 0.29867, -0.18199, 0.057982, -0.0076621),
    3: (-1.3646, -0.096749, 0.036023, -0.17794, 0.66117, -0.99609, 0.87102, -0.47048, 0.14614, -0.019946),
    4: (99.0, -0.13424, 0.44381, -1.1695, 2.0909, -2.4216, 1.7937, -0.80713, 0.19638, -0.019392),
    5: (2.9163, -0.17096, 0.44771, -1.1228, 2.0208, -2.345, 1.6801, -0.68004, 0.12174, -0.0023179),
    6: (-0.3738, -0.041617, 0.026136, 0.23395, -0.98981, 2.1987, -2.8954, 2.2701, -0.97225, 0.17488),
    7: (-4.2671, -0.07299, 0.18948, -0.91237, 2.637, -4.9576, 5.9987, -4.5121, 1.9309, -0.35776),
    8: (-53.5691, -0.20525, 0.52312, -1.7839, 4.1245, -6.4044, 6.3489, -3.8364, 1.2922, -0.1862),
    9: (50.7831, -0.27913, 0.65373, -2.1807, 5.1875, -7.9514, 7.5714, -4.3521, 1.3934, -0.19287),
    10: (66.8448, -0.18289, 0.19114, -0.69974, 1.6172, -2.0951, 1.5941, -0.71285, 0.17363, -0.017738),
    11: (21.9171, 0.011044, -0.10992, -0.23413, 0.60724, -0.64656, 0.40119, -0.15574, 0.035716, -0.0036443),
    12: (-6.2197, 0.11931, -0.23498, 0.097435, 0.016646, -0.018685, 0.0027257, 0.00063816, -0.00021628, 1.7033e-05),
    13: (-1.4366, -0.091644, -0.1939, 0.26777, -0.14, 0.040788, -0.0072246, 0.00077586, -4.651e-05, 1.1916e-06),
    14: (-6.3895, -0.22049, 0.15818, -0.080342, 0.030849, -0.0089927, 0.0018666, -0.00025382, 1.997e-05, -6.8145e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9236, 0.3, 1.54),  # 1
    (1.5856, 0.0406, None),
    (1.5397, 0.832, 1.55),
    (-125.5596, 0.03, None),
    (5.2655, 0.3, 1.67),  # 5
    (2.5933, 0.3065, None),
    (22.6211, 0.3984, 1.55),
    (22.5013, 0.1213, None),
    (14.1742, 0.3104, 1.67),
    (12.7852, 0.1919, None),  # 10
    (12.5866, 0.5956, 1.55),
    (-1.7229, 0.2909, None),
    (-3.0139, 0.3, 1.54),
    (1.7815, 0.6024, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.161, None),  # 16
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
