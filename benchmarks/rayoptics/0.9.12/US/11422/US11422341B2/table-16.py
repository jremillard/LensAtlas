"""Wide-angle lens, 6 elements, 1.96 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.096  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-41.3789, 0.33799, -0.36141, 0.3056, -0.17232, 0.060862, -0.012104, 0.0010142, 0.0, 0.0),
    2: (-0.2873, 1.0421, -1.9618, 3.8184, -5.4752, 5.5237, -3.4313, 0.90334, 0.0, 0.0),
    3: (0.3697, 0.083677, -0.75235, 2.1402, -4.6002, 5.4277, -3.1843, 0.69541, 0.0, 0.0),
    4: (1.7883, 0.089848, -0.9889, 8.2564, -40.576, 117.53, -178.89, 115.39, 0.0, 0.0),
    6: (2.9788, 0.058342, -2.2537, 35.898, -336.91, 1920.8, -6755.3, 14299.0, -16692.0, 8256.2),
    7: (2.3049, -0.55171, 1.6765, -1.9118, -15.311, 107.43, -338.12, 597.62, -574.2, 235.99),
    8: (-58.1699, -0.74364, 1.4624, -4.7422, 19.29, -63.731, 142.6, -198.91, 154.14, -49.939),
    9: (-11.5402, -0.38786, 0.56434, 0.25586, -3.0726, 6.5923, -6.9058, 3.4739, -0.50407, -0.10689),
    10: (-95.0, 0.042232, -0.6013, 3.606, -10.068, 16.221, -15.814, 9.1634, -2.8867, 0.37643),
    11: (-0.2716, 0.26054, -0.21637, -0.64789, 3.442, -6.3292, 6.3016, -3.5729, 1.0806, -0.13512),
    12: (-6.144, 0.39041, -1.3549, 0.90869, 1.0772, -3.2154, 3.5931, -2.1735, 0.69161, -0.089685),
    13: (-55.245, 0.52418, -1.252, 1.4857, -1.1475, 0.59345, -0.20271, 0.043831, -0.0054413, 0.00029585),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.9917, 0.362, 1.54),  # 1
    (7.3363, 0.3416, None),
    (1.35, 0.3662, 1.67),
    (1.651, 0.3593, None),
    (0.0, 0.0703, None),  # 5
    (2.519, 0.6012, 1.55),
    (-1.7509, 0.1326, None),
    (2.6204, 0.2646, 1.67),
    (1.5915, 0.1159, None),
    (-80.0938, 0.6375, 1.55),  # 10
    (-1.2091, 0.4404, None),
    (-1.8193, 0.4599, 1.54),
    (-18.2313, 0.3794, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.369, None),  # 15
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
