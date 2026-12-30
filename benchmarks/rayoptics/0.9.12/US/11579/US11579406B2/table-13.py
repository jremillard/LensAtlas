"""Miniature camera lens, 8 elements, 6.62 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.4287, -0.0037236, 0.00054348, -0.0023658, 0.0029081, -0.002315, 0.0010974, -0.00030662, 4.6063e-05, -2.9186e-06),
    2: (0.0, 0.00046858, -0.0015453, 0.0016871, -0.0034972, 0.0038465, -0.0022869, 0.00076218, -0.00013539, 1.0111e-05),
    3: (0.0, 0.010484, -0.0090057, -0.0012351, 0.0039259, -0.001669, -3.2847e-05, 0.00023552, -6.9439e-05, 6.6797e-06),
    4: (29.066, -0.0011558, -0.015979, 0.020017, -0.012584, 0.0037745, -0.00020208, -0.00017008, 3.9384e-05, -2.4876e-06),
    5: (89.4773, -0.017478, 0.0043139, 0.020411, -0.023523, 0.01262, -0.0039525, 0.00080864, -0.00011713, 9.5686e-06),
    6: (-0.1974, -0.0087988, 0.0067215, 0.013195, -0.024342, 0.021329, -0.011654, 0.0038741, -0.00066615, 4.1763e-05),
    7: (1.7263, -0.011532, -0.0062862, -0.0018402, 0.013957, -0.02205, 0.018845, -0.0092449, 0.0024915, -0.00028336),
    8: (10.0682, -0.0086304, -0.0026508, -0.0063541, 0.01459, -0.016803, 0.012047, -0.0052095, 0.0012795, -0.00013638),
    9: (43.7714, -0.02064, 0.010306, -0.030938, 0.045468, -0.044869, 0.028469, -0.011142, 0.0024414, -0.00022622),
    10: (0.0, -0.031207, 0.010779, -0.013108, 0.010532, -0.0064699, 0.0027548, -0.00074945, 0.00011622, -7.6605e-06),
    11: (0.0, -0.047825, 0.015102, -0.0066752, 0.003038, -0.001228, 0.00032746, -5.1802e-05, 4.4094e-06, -1.548e-07),
    12: (-18.0637, -0.018934, -0.0032943, 0.0038885, -0.0014463, 0.00024894, -1.5774e-05, -9.9092e-07, 1.9575e-07, -7.8644e-09),
    13: (0.0, 0.017494, -0.011911, 0.0031798, -0.00077501, 0.00014626, -2.0422e-05, 1.9301e-06, -1.0318e-07, 2.2761e-09),
    14: (0.0, 0.042523, -0.0080504, -0.00044237, 0.00044067, -9.7953e-05, 1.2158e-05, -8.7886e-07, 3.4287e-08, -5.5734e-10),
    15: (-1.0, -0.0066942, -0.0026676, 0.0011652, -0.00017248, 1.4189e-05, -7.1639e-07, 2.2202e-08, -3.897e-10, 2.9753e-12),
    16: (-1.0, -0.02674, 0.0036205, -0.00040087, 3.0717e-05, -1.4765e-06, 3.6871e-08, -9.8455e-11, -1.5261e-11, 2.2811e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.6861, 0.8373, 1.55),  # 1
    (13.2574, 0.1572, None),
    (94.5281, 0.2817, 1.55),
    (-76.26, 0.0317, None),
    (22.8009, 0.24, 1.67),  # 5
    (5.4125, 0.1984, None),
    (6.8499, 0.3208, 1.65),
    (8.8603, 0.4414, None),
    (-15.2381, 0.6135, 1.55),
    (-11.3369, 0.5761, None),  # 10
    (4.6538, 0.4228, 1.67),
    (4.2937, 0.4678, None),
    (9.8803, 0.5525, 1.55),
    (-6.0535, 1.0153, None),
    (-4.9266, 0.5659, 1.54),  # 15
    (4.654, 0.2937, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5738, None),  # 18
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
