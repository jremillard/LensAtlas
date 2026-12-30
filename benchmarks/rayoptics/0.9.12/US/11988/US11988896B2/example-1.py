"""Camera lens, 7 elements, 5.74564 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.959, -0.039, 0.364, -1.522, 4.057, -7.31, 9.258, -8.434, 5.593, -2.701),
    2: (22.248, -0.082, 0.507, -2.38, 7.396, -15.603, 23.116, -24.609, 19.044, -10.724),
    3: (17.232, -0.033, -0.057, 0.729, -3.322, 9.246, -17.242, 22.439, -20.805, 13.831),
    4: (3.145, -0.034, 0.197, -0.782, 1.037, 4.324, -24.782, 60.923, -92.199, 93.358),
    5: (95.0, 0.015, -0.43, 3.241, -15.137, 46.576, -98.781, 148.494, -160.566, 125.266),
    6: (90.861, -0.016, -0.107, 0.749, -3.2, 8.912, -17.115, 23.412, -23.182, 16.667),
    7: (-95.0, -0.076, 0.157, -0.948, 3.759, -10.162, 19.152, -25.672, 24.758, -17.209),
    8: (93.313, -0.05, -0.032, 0.207, -0.597, 1.049, -1.233, 1.006, -0.576, 0.23),
    9: (6.992, -0.08, 0.089, -0.112, 0.133, -0.123, 0.083, -0.041, 0.015, -0.004),
    10: (-94.848, -0.117, 0.084, -0.068, 0.055, -0.035, 0.016, -0.006, 0.001, 0.0),
    11: (-5.318, -0.016, 0.009, -0.012, 0.008, -0.003, 0.001, 0.0, 0.0, 0.0),
    12: (23.563, 0.037, -0.005, -0.011, 0.009, -0.004, 0.001, 0.0, 0.0, 0.0),
    13: (-95.0, -0.113, 0.058, -0.024, 0.008, -0.002, 0.0, 0.0, 0.0, 0.0),
    14: (-7.361, -0.057, 0.023, -0.008, 0.002, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.28041, 0.938587, 1.5462),  # 1
    (9.25794, 0.0462435, None),
    (6.71524, 0.273305, 1.6769),
    (3.91701, 0.463051, None),
    (-36.8655, 0.365451, 1.5704),  # 5
    (-15.2053, 0.208521, None),
    (274.567, 0.29276, 1.6769),
    (20.2197, 0.532776, None),
    (13.5185, 0.431686, 1.5704),
    (9.49223, 0.394963, None),  # 10
    (2.79911, 0.803752, 1.5366),
    (22.2452, 0.648331, None),
    (10.4071, 0.5, 1.5366),
    (1.96429, 0.321401, None),
    (0.0, 0.21, 1.5183),  # 15
    (0.0, 0.5697843, None),  # 16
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
