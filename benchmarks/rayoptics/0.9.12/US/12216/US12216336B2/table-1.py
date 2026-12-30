"""Wide-angle lens, 9 elements, 3.31 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.033838, -0.0085726, 0.0021716, -0.0003786, 4.2473e-05, -2.6652e-06, 6.9977e-08),
    2: (0.0, 0.0074091, -0.0036167, 0.0012791, -0.00032074, 4.3776e-05, -2.9907e-06, 8.103e-08),
    3: (0.0, -0.047537, 0.0073151, -0.00054598, 0.0025884, -0.0030797, 0.00099046, -0.00010585),
    4: (0.0, 0.0045077, 0.058786, -0.10862, 0.21299, -0.2075, 0.10737, -0.02194),
    5: (0.0, 0.0081581, 0.019211, -0.038707, 0.06982, -0.072229, 0.040884, -0.010379),
    6: (0.0, 0.0065393, -0.011438, 0.051073, -0.089984, 0.088087, -0.042499, 0.0075393),
    8: (0.0, -0.0023934, -0.0034968, -0.0029871, 0.0060915, -0.0071649, 0.0038503, -0.00070889),
    9: (0.0, -0.058725, -0.013115, 0.028516, -0.033107, 0.021353, -0.0076888, 0.0012094),
    10: (0.0, -0.049825, -0.042545, 0.033522, -0.01242, 0.001444, 0.00065978, -0.0001663),
    11: (0.0, -0.027175, -0.038435, 0.034123, -0.014241, 0.0030921, -0.00023791, -7.7098e-06),
    12: (0.0, -0.073163, 0.040831, -0.012198, 0.0017051, -5.9731e-06, -2.7565e-05, 2.4044e-06),
    13: (0.0, -0.16273, 0.060014, -0.011692, -0.00010685, 0.00066093, -0.00013693, 9.1466e-06),
    14: (-1.2994, -0.063018, -0.00032888, 0.0050678, -0.0018878, 0.00033903, -3.0153e-05, 1.0635e-06),
    15: (0.0, 0.041424, -0.034266, 0.01202, -0.0018778, 9.3331e-05, 6.05e-06, -5.8819e-07),
    16: (-0.6309, -0.13992, 0.0027905, 0.012402, -0.0040454, 0.0006067, -4.6269e-05, 1.4508e-06),
    17: (-0.9708, -0.1744, 0.051992, -0.008908, 0.00090985, -5.4453e-05, 1.7612e-06, -2.3692e-08),
    18: (-1.0662, -0.050691, 0.02756, -0.0058395, 0.00064376, -3.8182e-05, 1.1359e-06, -1.293e-08),
    19: (0.0, -0.033414, 0.008106, -0.001179, 0.00010088, -5.1285e-06, 1.4448e-07, -1.7455e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-584.1554, 0.6985, 1.57),  # 1
    (4.7829, 0.3303, None),
    (1.9763, 0.3239, 1.67),
    (1.8533, 0.6957, None),
    (8.1478, 0.3382, 1.54),  # 5
    (-217.7864, 0.0603, None),
    (0.0, 0.2234, None),
    (17.7423, 0.756, 1.54),
    (-3.8578, 0.3315, None),
    (7.7974, 0.2817, 1.67),  # 10
    (8.1832, 0.2456, None),
    (7.2128, 0.5049, 1.54),
    (3.8016, 0.2391, None),
    (2.3701, 1.0181, 1.54),
    (-4.0713, 0.3972, None),  # 15
    (2.9077, 0.25, 1.67),
    (2.3869, 0.4083, None),
    (-3.7069, 0.25, 1.67),
    (6.3125, 0.1973, None),
    (0.0, 0.21, 1.52),  # 20
    (0.0, 0.54, None),  # 21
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
