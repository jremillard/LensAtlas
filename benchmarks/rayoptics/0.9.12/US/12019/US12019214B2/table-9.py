"""Miniature camera lens, 8 elements, 9 mm, f/1.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.45  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.26166, 0.00064978, -0.00079801, 0.0013781, -0.00098088, 0.000368, -7.9956e-05, 9.7428e-06, -5.8629e-07, 1.2165e-08),
    2: (2.8908, -0.029248, 0.0041125, 0.035645, -0.043726, 0.024679, -0.0078657, 0.0014498, -0.00014404, 5.965e-06),
    3: (-9.9821, -0.027764, -0.0081936, 0.049389, -0.050012, 0.026338, -0.0081321, 0.0014768, -0.00014589, 6.0411e-06),
    4: (-7.7554, 0.041471, -0.024959, -0.050893, 0.08173, -0.050199, 0.016525, -0.0030753, 0.00030518, -1.257e-05),
    5: (2.4929, 0.051634, -0.021223, -0.080236, 0.11348, -0.068032, 0.022375, -0.0042049, 0.00042458, -1.7925e-05),
    6: (9.1913, 0.0018768, 0.0072859, -0.016534, 0.020079, -0.012958, 0.0046877, -0.00095556, 0.00010221, -4.4538e-06),
    7: (-14.725, -0.0080505, -0.0047749, 0.00049622, 0.0069263, -0.0069916, 0.0031122, -0.00073147, 8.8144e-05, -4.2776e-06),
    8: (-12.781, -0.020542, 2.6374e-05, 0.0054611, -0.0030726, 0.00043198, 0.00018036, -8.8318e-05, 1.4525e-05, -8.5803e-07),
    9: (-6.0929, -0.02504, 0.0056243, 0.0020623, -0.001559, 0.00042451, -0.00010448, 1.96e-05, -1.7269e-06, 0.0),
    10: (-0.25173, -0.026022, 0.0058224, 0.0011348, -0.0011681, 0.00044852, -0.00019802, 5.9746e-05, -9.3624e-06, 5.8751e-07),
    11: (8.5895, -0.016634, -0.0022539, -0.0029364, 0.0059107, -0.0054343, 0.0027532, -0.00080554, 0.00012378, -7.5727e-06),
    12: (9.6786, -0.01803, -0.0010347, 0.0026087, -0.0013668, 0.00016331, 0.0001291, -6.7057e-05, 1.2444e-05, -8.0947e-07),
    13: (-5.7478, -0.064897, -0.0014771, 0.0060941, -0.0012217, -0.0011362, 0.00080985, -0.00022798, 3.0565e-05, -1.59e-06),
    14: (-7.5718, -0.045939, -0.0035813, 0.008198, -0.0043182, 0.0012922, -0.00023771, 2.6394e-05, -1.609e-06, 4.1159e-08),
    15: (0.46612, -0.014398, -0.004528, 0.003998, -0.0013079, 0.00025172, -2.9806e-05, 2.1102e-06, -8.1415e-08, 1.3122e-09),
    16: (-10.969, -0.023373, -0.0011671, 0.0021189, -0.00063037, 0.00010666, -1.1638e-05, 8.1203e-07, -3.3095e-08, 5.9924e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.103, 0.943, 1.5444),  # 1
    (5.015, 0.077, None),
    (4.055, 0.3, 1.68),
    (2.897, 0.072, None),
    (4.32, 0.927, 1.5444),  # 5
    (16.45, 0.119, None),
    (3.582, 0.32, 1.68),
    (3.903, 0.788, None),
    (8.324, 0.38, 1.68),
    (6.851, 1.025, None),  # 10
    (-43.419, 0.5, 1.68),
    (-21.624, 0.556, None),
    (6.513, 0.5, 1.5444),
    (4.241, 1.097, None),
    (-8.062, 0.534, 1.5444),  # 15
    (111.32, 0.4, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.39, None),  # 18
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
