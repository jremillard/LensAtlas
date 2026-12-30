"""Miniature camera lens, 7 elements, 3.95 mm, f/1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1124, -0.0055911, 0.056993, -0.22184, 0.48241, -0.62517, 0.46334, -0.1796, 0.024369, 0.0014495),
    2: (-12.6703, -0.063435, -0.090401, 0.93071, -3.3366, 6.9764, -8.9958, 7.0024, -3.0174, 0.55262),
    4: (-17.5975, -0.13763, 0.24572, -0.85397, 3.8156, -10.458, 17.273, -16.993, 9.1935, -2.1065),
    5: (-1.7765, -0.048742, -0.19081, 2.5148, -11.954, 35.173, -64.942, 73.052, -45.703, 12.214),
    6: (-2.7016, 0.023251, -0.048838, -0.079351, -0.10273, 1.418, -4.0717, 5.5824, -3.8543, 1.1331),
    7: (99.0, 0.0043942, -0.095442, 0.031352, 0.67082, -4.876, 14.057, -20.638, 15.337, -4.5289),
    8: (-99.0, -0.17407, 0.26241, -1.8288, 7.5941, -21.063, 36.953, -39.063, 22.695, -5.5302),
    9: (-89.4048, -0.17192, 0.078399, -0.061871, -0.27147, 0.46371, -0.12667, -0.26332, 0.22955, -0.055038),
    10: (-99.0, -0.12206, -0.0046193, 0.30401, -0.88319, 1.4215, -1.5788, 1.1469, -0.47763, 0.08522),
    11: (-99.0, -0.11471, -0.021695, 0.16498, -0.24888, 0.21787, -0.14256, 0.070661, -0.021617, 0.0028383),
    12: (70.4367, 0.0707, -0.075491, -0.13111, 0.35891, -0.5301, 0.46591, -0.23929, 0.065971, -0.0075239),
    13: (-27.3224, 0.028159, 0.25744, -0.40394, 0.28852, -0.12267, 0.032691, -0.0054518, 0.0005342, -2.3988e-05),
    14: (98.4068, -0.15745, 0.1735, -0.089997, 0.026853, -0.0051141, 0.00064778, -5.3685e-05, 2.6527e-06, -5.9242e-08),
    15: (-7.3121, -0.093938, 0.059791, -0.028644, 0.0092467, -0.0020062, 0.00029246, -2.7871e-05, 1.5705e-06, -3.9248e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5709, 0.6399, 1.55),  # 1
    (5.711, 0.0895, None),
    (0.0, 0.03, None),
    (3.9383, 0.23, 1.67),
    (2.2833, 0.196, None),  # 5
    (9.933, 0.228, 1.55),
    (-22.4229, 0.1013, None),
    (20.6422, 0.168, 1.55),
    (11.1306, 0.25, None),
    (8.1153, 0.2932, 1.67),  # 10
    (7.8476, 0.3857, None),
    (13.8864, 0.5, 1.55),
    (-2.2158, 0.124, None),
    (31.1649, 0.56, 1.54),
    (1.2444, 0.2956, None),  # 15
    (0.0, 0.3164, 1.52),
    (0.0, 0.35, None),  # 17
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
