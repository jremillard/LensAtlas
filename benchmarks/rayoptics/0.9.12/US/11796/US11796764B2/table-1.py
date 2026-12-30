"""Camera lens, 7 elements, 38 mm, f/3.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    5: (-0.6856, 3.2923e-05, -1.496e-07, -3.6045e-09, -7.2078e-11, -4.5249e-12, 2.5488e-14, -1.1182e-15, -6.9351e-17, -1.5714e-18),
    6: (-2.2664, 9.3697e-05, -5.689e-07, -1.1178e-08, -2.973e-10, -7.7777e-12, -3.187e-13, -5.8554e-15, -8.4695e-17, 6.1814e-18),
    7: (0.0, -0.00018235, 3.7153e-06, -1.8196e-08, -2.6087e-10, -1.6655e-11, -2.9717e-13, -2.3168e-15, 2.4692e-17, 6.1489e-18),
    8: (0.071908, -0.00040643, 8.7645e-07, -7.6931e-08, 3.7457e-09, -5.1179e-11, -2.9616e-12, -3.6675e-14, -1.414e-15, -6.2653e-17),
    9: (0.066624, -0.00034314, 6.004e-06, -5.6471e-08, -1.3302e-09, 9.4807e-11, 2.5486e-14, -7.18e-14, -1.6552e-14, 1.6964e-16),
    10: (-3.917, -0.00037672, 9.6172e-06, -1.7071e-07, -5.2749e-10, -1.1509e-10, -1.9832e-11, -8.8397e-13, 2.5981e-15, 8.7574e-16),
    11: (3.4965, -0.00032773, -1.7493e-06, 2.7021e-07, -1.4153e-08, -1.9853e-10, -2.636e-11, -1.0944e-12, 9.9003e-15, 1.8211e-15),
    12: (-0.09703, -0.0007489, 1.0657e-05, 7.9532e-07, 2.8211e-08, -4.2341e-09, -4.8315e-12, 2.5693e-12, 1.3739e-13, -3.3511e-15),
    13: (-0.70889, -0.00066756, 5.2247e-06, 4.9932e-07, 2.1551e-08, 5.2141e-10, -9.6339e-11, -4.537e-13, -2.0918e-12, 2.007e-13),
    14: (-10.569, -0.00047328, -3.075e-06, 1.353e-07, 1.1652e-08, -5.5284e-10, -5.7823e-10, 5.9639e-11, 5.9679e-13, -1.1348e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (0.0, 6.3, 1.723),
    (0.0, 6.3, 1.723),
    (0.0, 9.0, None),
    (10.139, 4.328, 1.537),  # 5
    (-24.808, 0.1, None),
    (0.0, 2.346, 1.621),
    (7.781, 3.264, None),
    (9.127, 2.445, 1.679),
    (29.427, 0.198, None),  # 10
    (22.923, 1.159, 1.621),
    (6.13, 2.132, None),
    (14.307, 1.029, 1.547),
    (58.747, 3.318, None),
    (0.0, 0.0, None),  # 15
    (0.0, 6.3, None),
    (0.0, 6.3, None),
    (0.0, 1.0, None),
    (0.0, 0.21, 1.519),
    (0.0, 2.144, None),  # 20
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
