"""Wide-angle lens, 8 elements, 4.71 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.9639, -0.081146, 0.0098308, 0.016631, -0.012227, 0.0046936, -0.0012254, 0.00021927, -2.3688e-05, 1.1339e-06),
    2: (-0.0304, -0.051814, 0.0025713, 0.034786, -0.052647, 0.038794, -0.016501, 0.0041605, -0.0005829, 3.5086e-05),
    3: (-1.9239, -0.048851, 0.080087, -0.071492, 0.034526, -0.012264, 0.0045093, -0.0013855, 0.00024655, -1.812e-05),
    4: (0.6063, -0.22121, 0.30255, -0.32039, 0.25571, -0.14939, 0.060038, -0.015388, 0.0022479, -0.00014203),
    5: (-0.1347, -0.11514, 0.19618, -0.23483, 0.2184, -0.1533, 0.076574, -0.025733, 0.0051241, -0.00044128),
    6: (0.0637, 0.033426, -0.020975, 0.026241, -0.038601, 0.04758, -0.038729, 0.018494, -0.0047486, 0.00051915),
    7: (1.5033, -0.064555, 0.029564, -0.044807, 0.057455, -0.060193, 0.039733, -0.015071, 0.003488, -0.00056004),
    8: (4.2556, -0.085991, 0.040279, 0.0085365, -0.13783, 0.28046, -0.31601, 0.21261, -0.079238, 0.012438),
    10: (9.3994, -0.032948, 0.0090759, -0.029231, 0.050003, -0.09181, 0.13011, -0.1113, 0.051139, -0.0099706),
    11: (1.1625, -0.008862, -0.015426, 0.03525, -0.11649, 0.212, -0.22598, 0.14447, -0.05176, 0.007967),
    12: (55.0, -0.0034915, 0.019331, -0.067752, 0.14508, -0.21074, 0.19817, -0.11548, 0.03775, -0.0051681),
    13: (-0.8134, -0.011914, -0.029075, 0.091168, -0.18909, 0.24911, -0.21286, 0.11446, -0.035404, 0.0048709),
    14: (5.7145, -0.019398, -0.012052, 0.019754, -0.022458, 0.013763, -0.0051486, 0.001234, -0.00018749, 1.4414e-05),
    15: (-4.9065, -0.014678, -0.0017775, 0.0051157, -0.0050484, 0.0023886, -0.00060337, 8.5914e-05, -6.5976e-06, 2.146e-07),
    16: (-3.0544, 0.037081, -0.025433, 0.0082122, -0.0015552, 0.00018889, -1.4931e-05, 7.4286e-07, -2.1121e-08, 2.6189e-10),
    17: (-3.9461, 0.051615, -0.027704, 0.0082255, -0.0016162, 0.00021308, -1.8623e-05, 1.0313e-06, -3.2621e-08, 4.4732e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.0311, 0.203, 1.64),  # 1
    (3.077, 0.1936, None),
    (10.2128, 0.182, 1.74),
    (4.1004, 0.03, None),
    (2.643, 0.6449, 1.74),  # 5
    (-6.2505, 0.0321, None),
    (2.9892, 0.3287, 1.65),
    (5.9121, 0.047, None),
    (0.0, 0.0977, None),
    (6.2493, 0.2, 1.76),  # 10
    (2.7923, 0.3181, None),
    (96.3697, 0.4314, 1.49),
    (-4.5706, 1.0897, None),
    (-5.891, 0.5541, 1.76),
    (-3.6727, 1.1447, None),  # 15
    (-1.7834, 0.2831, 1.64),
    (-8.1025, 0.2734, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2365, None),  # 19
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
