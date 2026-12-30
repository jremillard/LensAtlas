"""Wide-angle lens, 7 elements, 5.26 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-95.1168, 0.011622, 0.0048485, -0.0041416, 0.0031404, -0.0017888, 0.00064918, -0.00014648, 1.8726e-05, -1.0324e-06),
    2: (-80.9517, 0.018386, 0.014251, -0.021987, 0.024172, -0.017435, 0.0080266, -0.0022959, 0.00036987, -2.5453e-05),
    3: (0.3195, -0.020507, 0.024893, -0.044659, 0.055224, -0.046564, 0.025747, -0.0089593, 0.0017655, -0.00014516),
    4: (1.9832, -0.034481, 0.0098516, -0.010789, 0.017759, -0.025198, 0.023198, -0.012636, 0.0037202, -0.00044442),
    6: (-24.9483, -0.017408, -0.0040223, -0.0040469, 0.010075, -0.014941, 0.012539, -0.0060045, 0.0015165, -0.00014894),
    7: (1.0029, -0.015647, -0.018525, 0.031288, -0.045166, 0.041219, -0.024136, 0.0087705, -0.0018065, 0.00016162),
    8: (0.0347, 0.0099403, -0.030362, 0.0077075, 0.024225, -0.03133, 0.019142, -0.0064739, 0.0011553, -8.436e-05),
    9: (0.7468, 0.074958, -0.13638, 0.095207, -0.041286, 0.011872, -0.002126, 0.00020231, -6.0576e-06, -1.8841e-07),
    10: (99.0, 0.1008, -0.10927, 0.070133, -0.032096, 0.010323, -0.0022634, 0.0003202, -2.6296e-05, 9.5042e-07),
    11: (1.1061, -0.018248, 0.025958, -0.013301, 0.0028057, -4.1572e-05, -0.00010338, 2.1652e-05, -1.8668e-06, 6.0752e-08),
    12: (-4.208, 0.020343, -0.018898, 0.0048185, -0.00073804, 8.5341e-05, -1.0151e-05, 1.0221e-06, -5.7818e-08, 1.2768e-09),
    13: (-0.2225, 0.037917, -0.031732, 0.0095894, -0.0017598, 0.00020939, -1.6395e-05, 8.2071e-07, -2.3794e-08, 3.0245e-10),
    14: (-0.9406, -0.090634, 0.0048792, 0.0015177, -0.00034305, 3.5039e-05, -2.1127e-06, 7.7037e-08, -1.5748e-09, 1.3891e-11),
    15: (-0.9957, -0.10671, 0.020044, -0.0026541, 0.0002364, -1.3842e-05, 5.1939e-07, -1.1844e-08, 1.4573e-10, -7.0607e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.9046, 0.3052, 1.68),  # 1
    (-8.849, 0.03, None),
    (3.0253, 0.5381, 1.55),
    (5.1588, 0.1668, None),
    (0.0, 0.3226, None),  # 5
    (35.6206, 0.7498, 1.55),
    (-5.0106, 1.0212, None),
    (-1.9872, 0.3129, 1.68),
    (-4.335, 0.03, None),
    (-76.1427, 0.838, 1.55),  # 10
    (-5.8189, 0.0306, None),
    (2.8562, 0.6502, 1.67),
    (4.7259, 0.9156, None),
    (2.3484, 0.5926, 1.54),
    (1.4766, 0.8975, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.2177, None),  # 17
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
