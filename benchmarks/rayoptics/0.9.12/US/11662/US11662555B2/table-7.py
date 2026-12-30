"""Camera lens, 8 elements, 4.38 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0974, -0.00027987, 0.011052, -0.03488, 0.062128, -0.06729, 0.041836, -0.01368, 0.001487, 9.53e-05),
    2: (17.2968, -0.011419, 0.001108, 0.070149, -0.20128, 0.304, -0.27992, 0.15415, -0.04659, 0.005938),
    3: (-80.9541, -0.034704, 0.012541, 0.071313, -0.16559, 0.21592, -0.16365, 0.064389, -0.00775, -0.00119),
    4: (4.0993, -0.063988, 0.004344, 0.02269, 0.034827, -0.24224, 0.51253, -0.54139, 0.28877, -0.06034),
    5: (99.0, -0.032072, -0.07273, -0.11639, 0.86023, -2.4889, 4.0437, -3.7445, 1.8454, -0.37447),
    6: (23.7949, 0.1993, -0.91702, 0.61199, 1.9722, -5.1125, 5.7757, -3.7569, 1.386, -0.22432),
    7: (48.0767, 0.18578, -0.75012, -0.0588, 3.4796, -6.8762, 6.8818, -4.1448, 1.479, -0.24177),
    8: (45.5406, -0.14347, 0.53033, -1.4525, 2.2281, -2.0396, 1.2047, -0.55468, 0.21139, -0.0422),
    9: (-54.186, -0.21135, 0.80776, -1.8898, 2.6686, -2.7537, 2.3432, -1.5757, 0.67296, -0.12716),
    10: (97.7405, -0.086659, 0.36958, -0.7747, 0.88638, -0.60009, 0.23268, -0.04277, 0.000363, 0.000753),
    11: (-26.2615, -0.048458, 0.059593, -0.17611, 0.25926, -0.24669, 0.14217, -0.04594, 0.006275, 0.0),
    12: (-25.5957, 0.055076, -0.13226, 0.11938, -0.07304, 0.029413, -0.00746, 0.001077, -6.8e-05, 0.0),
    13: (-8.9548, 0.084402, -0.17282, 0.15098, -0.09787, 0.041725, -0.0105, 0.001401, -7.6e-05, 0.0),
    14: (-78.3663, 0.027344, -0.05633, 0.034109, -0.01611, 0.005036, -0.00089, 7.77e-05, -2.4e-06, 0.0),
    15: (-12.7684, -0.15794, 0.029133, 0.011519, -0.00744, 0.001909, -0.00027, 2.15e-05, -7.2e-07, 0.0),
    16: (-0.8109, -0.21731, 0.09785, -0.03871, 0.011188, -0.00212, 0.000245, -1.5e-05, 4.12e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8547, 0.75, 1.55),  # 1
    (76.7835, 0.0369, None),
    (8.1191, 0.2353, 1.65),
    (3.1246, 0.3923, None),
    (41.8652, 0.3522, 1.55),  # 5
    (-5.9251, 0.0252, None),
    (-8.7429, 0.2398, 1.55),
    (-8.6479, 0.0835, None),
    (-5.8262, 0.2034, 1.66),
    (-14.4988, 0.2781, None),  # 10
    (6.756, 0.478, 1.55),
    (6.1163, 0.1662, None),
    (7.4801, 0.5771, 1.65),
    (7.0186, 0.1681, None),
    (2.6259, 0.5978, 1.54),  # 15
    (1.5996, 0.3514, None),
    (0.0, 0.1155, 1.52),
    (0.0, 0.3287, None),  # 18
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
