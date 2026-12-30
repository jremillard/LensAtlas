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
    1: (16.6395, 0.090884, -0.04124, 0.019418, -0.0070077, 0.001627, -0.00021107, 8.9365e-06, 9.9243e-07, -9.9011e-08),
    2: (-99.0, 0.13097, -0.086771, 0.066846, -0.045656, 0.020058, -0.005437, 0.00089507, -8.2909e-05, 3.3322e-06),
    3: (2.6895, 0.027927, -0.14556, 0.27262, -0.53682, 0.71816, -0.59036, 0.29431, -0.082112, 0.0098259),
    4: (2.0506, 0.025777, -0.038371, -0.043207, -0.12382, 1.647, -4.8631, 7.0859, -5.2372, 1.5855),
    6: (23.9891, -0.010233, 0.055022, -0.72259, 3.6078, -10.58, 18.556, -19.0, 10.304, -2.2137),
    7: (0.0088, -0.036314, -0.019646, 0.25905, -0.88085, 1.6367, -1.9165, 1.3918, -0.57203, 0.10118),
    8: (17.0119, -0.095861, 0.032807, 0.022572, -0.050955, 0.02086, 0.016038, -0.018828, 0.0067786, -0.00085364),
    9: (-0.0505, -0.061951, -0.0016116, 0.040166, -0.044052, 0.025353, -0.0084661, 0.0015684, -0.00013468, 2.46e-06),
    10: (0.2328, 0.0071194, -0.0097819, 0.010832, -0.026763, 0.04858, -0.060302, 0.05147, -0.028855, 0.010279),
    11: (-0.0778, -0.21678, -0.01822, 0.19732, -0.34727, 0.38702, -0.29885, 0.16259, -0.062049, 0.016256),
    12: (-1.0023, -0.12979, 0.069373, -0.032151, 0.012296, -0.0040808, 0.0010812, -0.00020712, 2.7146e-05, -2.349e-06),
    13: (-1.0257, 0.20382, -0.1098, 0.052402, -0.018255, 0.0042633, -0.00066096, 6.7399e-05, -4.3495e-06, 1.5794e-07),
    14: (-0.9443, -0.0062422, -0.10482, 0.062872, -0.01817, 0.0030231, -0.00028751, 1.1459e-05, 6.0001e-07, -1.0681e-07),
    15: (-0.9976, -0.20716, 0.074219, -0.023676, 0.0063921, -0.0013188, 0.00019582, -2.0447e-05, 1.4795e-06, -7.2404e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-12.8012, 0.4595, 1.54),  # 1
    (573.5824, 0.5315, None),
    (4.2204, 0.2729, 1.57),
    (3.59, 0.2907, None),
    (0.0, 0.0114, None),  # 5
    (20.1159, 0.9521, 1.54),
    (-1.8567, 0.0719, None),
    (8.3792, 0.373, 1.67),
    (3.2304, 0.5821, None),
    (-4.0292, 0.6219, 1.54),  # 10
    (2.6293, 0.0408, None),
    (1.5594, 1.1758, 1.55),
    (-1.7726, 0.2803, None),
    (2.6256, 0.6209, 1.65),
    (1.0944, 0.6184, None),  # 15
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
