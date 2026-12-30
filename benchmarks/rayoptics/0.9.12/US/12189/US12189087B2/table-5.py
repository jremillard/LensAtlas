"""Miniature camera lens, 10 elements, 5.5 mm, f/1.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -0.015397, 0.02888, -0.021882, 0.0082929, -0.0016594, 0.0001679, -6.7746e-06),
    2: (0.0, -0.026195, 0.017223, -0.0097086, 0.0035144, -0.00075395, 8.7337e-05, -4.2176e-06),
    3: (0.0, 0.02665, 0.0068282, -0.010997, 0.0043022, -0.00079511, 7.0271e-05, -2.3053e-06),
    4: (0.0, 0.078557, -0.041554, 0.021547, -0.0095444, 0.0026653, -0.00040111, 2.4865e-05),
    5: (0.0, -0.03135, 0.0016643, 0.0011709, -0.0011134, 0.00054189, -0.00011863, 9.3137e-06),
    6: (0.0, -0.038832, 0.0079036, -0.0056909, 0.0036231, -0.0012021, 0.00022845, -1.8492e-05),
    7: (0.0, 0.025602, -0.031011, 0.023962, -0.012861, 0.0040757, -0.00067873, 4.6554e-05),
    8: (0.0, -0.020716, 0.031706, -0.024613, 0.010632, -0.002646, 0.00034673, -1.7306e-05),
    9: (0.0, -0.0024211, -0.012638, 0.0024492, -0.0019952, 0.0011881, -0.00026615, 2.1829e-05),
    10: (0.0, 0.0072644, -0.017293, 0.0062052, -0.0024091, 0.00077484, -0.00012322, 7.6835e-06),
    11: (0.0, -0.037663, -0.0026295, 0.010432, -0.0044869, 0.00073163, -2.9858e-05, -1.887e-06),
    12: (0.0, -0.049276, 0.0054848, 0.0028996, -0.0013316, 0.0001425, 7.4009e-06, -1.3283e-06),
    13: (0.0, -0.010757, 0.0038488, -0.00019847, -7.953e-05, 1.6059e-05, -1.1837e-06, 3.1407e-08),
    14: (-1.0, -0.00091445, 0.0036561, -0.0012133, 0.0002472, -2.81e-05, 1.5695e-06, -3.3665e-08),
    15: (0.0, 0.017217, -0.0099266, 0.0031517, -0.00059136, 6.19e-05, -3.3655e-06, 7.4817e-08),
    16: (0.0, -0.016499, -0.0038313, 0.0024428, -0.00046169, 4.3186e-05, -2.034e-06, 3.8443e-08),
    17: (-1.0, -0.021953, 0.0029346, -0.0002847, 2.0676e-05, -1.014e-06, 2.9164e-08, -3.662e-10),
    18: (0.0, 0.013121, -0.0025779, 0.00029511, -2.1841e-05, 9.8461e-07, -2.398e-08, 2.4025e-10),
    19: (-1.0, 0.015571, -0.0030917, 0.0005528, -6.0422e-05, 3.7992e-06, -1.2609e-07, 1.6982e-09),
    20: (0.0, -0.0020876, -9.0105e-05, 1.2657e-05, -6.9114e-07, 1.693e-08, -1.2169e-10, -7.6648e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.0011, 0.7801, 1.55),  # 1
    (5.81, 0.0294, None),
    (14.4314, 0.2119, 1.66),
    (15.1719, 0.0249, None),
    (2.9216, 0.2118, 1.64),  # 5
    (2.8073, 0.1766, None),
    (5.4444, 0.2822, 1.56),
    (5.2028, 0.62, None),
    (21.5774, 0.2113, 1.67),
    (3379.4078, 0.1512, None),  # 10
    (173.7411, 0.2338, 1.59),
    (8.0209, 0.1461, None),
    (-8.1221, 0.6962, 1.61),
    (-3.2567, 0.02, None),
    (-9.9589, 0.21, 1.57),  # 15
    (-70.147, 0.1105, None),
    (3.9114, 0.9556, 1.59),
    (-20.0835, 1.4748, None),
    (-2.7561, 0.21, 1.67),
    (34.594, 0.0316, None),  # 20
    (0.0, 0.21, 1.52),
    (0.0, 0.64, None),  # 22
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
