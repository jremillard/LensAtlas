"""Miniature camera lens, 7 elements, 6.16 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.0031, -0.0027104, -0.0016288, 0.0020147, -0.0036564, 0.0035234, -0.0021821, 0.00081359, -0.00017105, 1.5265e-05),
    3: (-2.3936, -0.023004, 0.044819, -0.049746, 0.050849, -0.041033, 0.022597, -0.0078077, 0.0015217, -0.00012746),
    4: (78.3911, -0.038776, 0.051425, -0.071224, 0.096213, -0.090026, 0.053869, -0.019811, 0.0040935, -0.000366),
    5: (0.029, -0.15709, 0.12999, -0.26166, 0.4982, -0.59601, 0.43629, -0.19022, 0.045248, -0.004524),
    6: (-0.028, -0.1644, 0.096414, -0.21594, 0.52197, -0.68113, 0.48351, -0.17873, 0.028054, -0.00053862),
    7: (-0.5997, -0.0023664, -0.0016051, -0.00089747, 0.29875, -0.63581, 0.72336, -0.53844, 0.25768, -0.057288),
    8: (0.0102, -0.020806, 0.024457, 0.16704, -0.38729, 0.71856, -0.92375, 0.71567, -0.29383, 0.04901),
    9: (0.0671, -0.040325, 0.079785, -0.14749, 0.5996, -1.4124, 2.0088, -1.7219, 0.8193, -0.16355),
    10: (91.3506, -0.09179, -0.053999, 0.23507, -0.86856, 1.9334, -2.6994, 2.2953, -1.0978, 0.22674),
    11: (10.599, -0.089736, 0.010166, -0.018234, -0.024138, 0.12888, -0.20468, 0.16432, -0.068934, 0.012145),
    12: (-96.5907, -0.10069, -0.0049788, 0.051962, -0.19725, 0.24454, -0.14879, 0.049206, -0.008472, 0.0005944),
    13: (-83.3649, -0.15489, 0.17999, -0.22039, 0.13069, -0.034465, 0.001136, 0.0015032, -0.00033312, 2.29e-05),
    14: (2.8202, -0.29664, 0.42416, -0.35915, 0.19541, -0.06977, 0.01643, -0.0024814, 0.00021979, -8.7366e-06),
    15: (9.0599, -0.28648, 0.31338, -0.25277, 0.14368, -0.0566, 0.014884, -0.0024728, 0.00023371, -9.5323e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.8527, None),  # 1
    (1.8907, 1.2441, 1.55),
    (-11.1023, 0.03, None),
    (46.2405, 0.24, 1.67),
    (2.4038, 0.0378, None),  # 5
    (1.94, 0.2779, 1.65),
    (2.4477, 0.2707, None),
    (4.8809, 0.24, 1.55),
    (2.7846, 0.6169, None),
    (-12.3605, 0.3842, 1.67),  # 10
    (-6.7096, 0.6426, None),
    (5.7916, 0.2443, 1.55),
    (5.7042, 0.4331, None),
    (-6.145, 0.4848, 1.54),
    (10.2243, 0.3937, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.2998, None),  # 17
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
