"""Miniature camera lens, 6 elements, 6.25 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-3.702, 0.060097, -0.030927, 0.052066, -0.072993, 0.067871, -0.039784, 0.014149, -0.0027857, 0.00023183),
    2: (50.0, -0.39095, 1.2237, -2.1611, 2.53, -1.9999, 1.0493, -0.34845, 0.065939, -0.0053865),
    3: (-79.0953, -0.36966, 1.1497, -2.08, 2.4856, -2.0107, 1.0861, -0.37368, 0.073688, -0.0063063),
    4: (38.233, 0.066997, 0.060548, -0.40918, 0.74223, -0.78387, 0.53988, -0.23893, 0.06109, -0.0067874),
    6: (-81.17, 0.4056, -0.69837, 0.91809, -0.88144, 0.61853, -0.25452, 0.028193, 0.017201, -0.0049736),
    7: (-99.0, 0.34703, -0.68601, 0.77796, 0.056111, -1.8446, 3.3041, -2.9579, 1.3946, -0.27762),
    8: (23.3924, -0.095276, -0.15515, 0.23925, -0.21783, -0.17833, 0.92196, -1.2219, 0.73792, -0.17796),
    9: (20.6408, -0.057206, -0.073355, 0.15512, -0.21878, 0.31253, -0.30404, 0.19069, -0.072496, 0.012447),
    10: (8.6488, -0.08236, -0.0089327, 0.0036929, 0.0067067, -0.014837, 0.015838, -0.00829, 0.0021014, -0.00020709),
    11: (-3.4163, -0.096084, 0.04559, -0.053587, 0.047084, -0.030466, 0.013198, -0.0035121, 0.00051221, -3.0743e-05),
    12: (-21.7056, -0.10558, 0.062523, -0.036152, 0.016078, -0.0056877, 0.00080739, 0.00017939, -6.8549e-05, 5.7542e-06),
    13: (-77.6851, -0.086315, 0.031789, -0.01392, 0.0050492, -0.0015081, 0.00028439, -2.6163e-05, 6.7573e-07, 3.6387e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9581, 1.1479, 1.55),  # 1
    (-49.228, 0.0296, None),
    (40.8658, 0.33, 1.68),
    (89.0986, 0.1459, None),
    (0.0, 0.048, None),  # 5
    (-7.3508, 0.279, 1.55),
    (5.0831, 0.4122, None),
    (5.8133, 0.3368, 1.68),
    (6.0957, 0.9937, None),
    (11.4585, 0.279, 1.55),  # 10
    (3.3779, 0.4551, None),
    (7.5801, 0.5487, 1.68),
    (6.6515, 0.2756, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5087, None),  # 15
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
