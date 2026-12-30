"""Miniature camera lens, 7 elements, 4.05 mm, f/1.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.095, -0.010358, 0.0075295, -0.025266, 0.018032, -0.0045578, -0.0035957, 0.0028231, -0.00076213, 7.6129e-05),
    2: (1.475, 0.0084945, -0.073823, 0.087616, -0.17942, 0.23043, -0.16037, 0.062086, -0.012718, 0.0010795),
    3: (-80.5551, -0.011082, -0.048523, 0.06667, -0.13971, 0.22137, -0.1876, 0.086082, -0.020435, 0.0019867),
    4: (-24.0266, -0.009671, -0.080345, 0.2119, -0.46911, 0.74726, -0.73732, 0.4259, -0.13258, 0.017304),
    6: (-0.9291, -0.053138, 0.028887, -0.11729, 0.21792, -0.2959, 0.25194, -0.12659, 0.037146, -0.0050375),
    7: (19.8332, -0.0039354, -0.052301, 0.080645, -0.19245, 0.19339, -0.078476, -0.0058999, 0.017202, -0.0045217),
    8: (14.603, 0.036977, -0.31697, 0.21685, 0.79139, -2.4668, 3.1884, -2.1593, 0.75442, -0.10844),
    9: (34.2308, 0.18427, -0.83417, 1.2103, -0.82897, -0.094584, 0.64893, -0.48078, 0.15152, -0.018082),
    10: (3.4145, 0.16348, -0.53235, 0.82742, -0.92359, 0.70216, -0.34859, 0.10789, -0.018877, 0.0014115),
    11: (-81.2665, 0.018561, -0.030311, 0.043829, -0.080067, 0.069633, -0.033104, 0.009162, -0.0014095, 9.3916e-05),
    12: (-19.3514, -0.046184, 0.049343, -0.17988, 0.19267, -0.10735, 0.033464, -0.0054014, 0.00033295, 3.5665e-06),
    13: (-7.7879, 0.15234, -0.10711, -0.052731, 0.082455, -0.036834, 0.0074803, -0.00054466, -2.8669e-05, 4.5505e-06),
    14: (-0.0526, 0.12795, -0.13266, -0.0074154, 0.072375, -0.045152, 0.013516, -0.0022135, 0.00019072, -6.7794e-06),
    15: (-32.754, 0.070656, -0.17703, 0.14011, -0.062515, 0.017213, -0.0029738, 0.00031358, -1.8423e-05, 4.6172e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9316, 0.6871, 1.55),  # 1
    (4.5263, 0.1, None),
    (6.3229, 0.2, 1.67),
    (3.0207, 0.1093, None),
    (0.0, 0.1, None),  # 5
    (2.0615, 0.4527, 1.55),
    (6.7407, 0.595, None),
    (-4.9055, 0.2256, 1.65),
    (-8.7051, 0.1, None),
    (4.3924, 0.45, 1.55),  # 10
    (3.7728, 0.2046, None),
    (2.8936, 0.5475, 1.65),
    (-7.183, 0.2583, None),
    (-2.9924, 0.2, 1.54),
    (2.6434, 0.77, None),  # 15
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
