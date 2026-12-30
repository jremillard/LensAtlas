"""Miniature camera lens, 7 elements, 6.24 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.0033, -0.002343, -0.0034694, 0.0058049, -0.0081934, 0.006774, -0.0035659, 0.0011431, -0.00020831, 1.6444e-05),
    3: (-2.2739, -0.021309, 0.033038, -0.020251, 0.010697, -0.007695, 0.0051936, -0.00221, 0.00050627, -4.7962e-05),
    4: (53.867, -0.033838, 0.026692, -0.011989, 0.013283, -0.018372, 0.015282, -0.0071979, 0.0018019, -0.00018846),
    5: (0.0254, -0.1509, 0.074689, -0.04833, 0.062449, -0.085018, 0.08135, -0.046697, 0.014349, -0.0018359),
    6: (-0.0184, -0.16091, 0.041931, 0.030052, 0.007042, -0.10562, 0.13367, -0.075323, 0.020643, -0.0022988),
    7: (-0.4496, -0.0040676, 0.014239, -0.090999, 0.72766, -1.7488, 2.3257, -1.8416, 0.82145, -0.15817),
    8: (0.3413, -0.019321, 0.0049317, 0.27873, -0.69008, 1.2079, -1.4377, 1.0657, -0.43428, 0.073949),
    9: (0.1263, -0.044478, 0.10654, -0.29272, 1.1098, -2.5149, 3.488, -2.9222, 1.3633, -0.26981),
    10: (77.0426, -0.084495, -0.078299, 0.24916, -0.64174, 1.0322, -1.0598, 0.67231, -0.25198, 0.045064),
    11: (9.8551, -0.084834, 0.013136, -0.079321, 0.18367, -0.24405, 0.19724, -0.095468, 0.024079, -0.0020513),
    12: (-99.0, -0.10298, -0.012021, 0.087077, -0.27624, 0.3318, -0.20029, 0.065994, -0.011336, 0.00079442),
    13: (-50.0326, -0.16274, 0.18892, -0.21715, 0.10498, -0.0041491, -0.015221, 0.0061296, -0.0010031, 6.2289e-05),
    14: (2.8659, -0.29039, 0.42708, -0.37294, 0.20809, -0.075649, 0.01804, -0.0027516, 0.00024593, -9.8668e-06),
    15: (4.762, -0.29371, 0.32295, -0.26711, 0.15541, -0.062223, 0.016529, -0.0027625, 0.00026203, -1.0719e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.8716, None),  # 1
    (1.8907, 1.2462, 1.55),
    (-10.8545, 0.03, None),
    (44.8167, 0.24, 1.67),
    (2.3644, 0.0381, None),  # 5
    (1.9028, 0.2815, 1.65),
    (2.4481, 0.268, None),
    (4.2585, 0.24, 1.55),
    (2.4948, 0.6332, None),
    (-12.8565, 0.3796, 1.67),  # 10
    (-7.0347, 0.6239, None),
    (8.3459, 0.2412, 1.55),
    (8.3154, 0.4068, None),
    (-6.5034, 0.5182, 1.54),
    (8.4931, 0.3936, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.2997, None),  # 17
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
