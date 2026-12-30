"""Wide-angle lens, 7 elements, 3.36 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.094177, -0.044775, 0.019864, -0.0066808, 0.0015422, -0.00022111, 1.5733e-05, -1.231e-08, -4.7739e-08),
    2: (0.0, 0.12333, -0.058459, 0.014801, 0.0095588, -0.014816, 0.0077166, -0.0020128, 0.00026518, -1.4115e-05),
    3: (0.0, -0.0022581, -0.065514, 0.027242, 0.0080373, -0.11096, 0.19251, -0.13984, 0.04767, -0.0063434),
    4: (0.0, 0.032909, -0.29585, 1.8302, -7.6161, 19.872, -32.49, 32.469, -18.096, 4.3194),
    6: (-99.0, -0.0081474, 0.032979, -0.41731, 1.9894, -5.8949, 10.969, -12.516, 8.0166, -2.2137),
    7: (0.0, -0.062727, 0.12215, -0.21841, 0.20078, -0.0094155, -0.25174, 0.32155, -0.17671, 0.037447),
    8: (0.0, -0.12437, 0.15099, -0.25987, 0.36091, -0.36217, 0.24142, -0.099424, 0.022468, -0.0020806),
    9: (0.0, -0.073321, 0.037386, -0.022649, 0.014817, -0.0087661, 0.0038141, -0.0010631, 0.00016483, -1.0655e-05),
    10: (0.0, -0.0031664, -0.016158, 0.086227, -0.18257, 0.23222, -0.20077, 0.1237, -0.054163, 0.016336),
    11: (0.0, -0.23277, 0.039139, 0.058745, -0.090865, 0.068815, -0.031765, 0.0086923, -0.0010323, -0.00011609),
    12: (-1.0, -0.13266, 0.076331, -0.035839, 0.012299, -0.0032086, 0.00063858, -9.4336e-05, 9.9559e-06, -7.185e-07),
    13: (-1.0, 0.18345, -0.080333, 0.03297, -0.011513, 0.0029783, -0.00054712, 7.081e-05, -6.4111e-06, 3.9787e-07),
    14: (-1.0752, -0.026776, -0.088519, 0.065431, -0.025438, 0.0065235, -0.0011684, 0.00014787, -1.3111e-05, 7.94e-07),
    15: (-1.0, -0.21471, 0.075939, -0.021363, 0.0046812, -0.00078879, 0.00010063, -9.5367e-06, 6.5445e-07, -3.1335e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-12.8012, 0.4595, 1.54),  # 1
    (8.6186, 0.5759, None),
    (2.8276, 0.3229, 1.57),
    (3.5589, 0.3239, None),
    (0.0, 0.0075, None),  # 5
    (20.3866, 0.9905, 1.54),
    (-1.8079, 0.0835, None),
    (9.5401, 0.373, 1.67),
    (3.3956, 0.5913, None),
    (-3.808, 0.5835, 1.54),  # 10
    (2.7516, 0.035, None),
    (1.6561, 1.141, 1.55),
    (-1.9007, 0.2927, None),
    (2.2756, 0.58, 1.65),
    (1.0631, 0.6381, None),  # 15
    (0.0, 0.21, 1.51),
    (0.0, 0.6814, None),  # 17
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
