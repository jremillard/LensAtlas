"""Projection lens, 19 elements, 8.745 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 0.44  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 2.5934e-05, -5.3719e-08, 1.3976e-10, -2.5252e-13, 2.1773e-16, -5.1783e-21, -8.525e-23),
    4: (-0.62208, -4.8889e-05, 1.9998e-07, -1.1098e-09, 5.235e-12, -2.5752e-14, 6.6032e-17, -6.8633e-20),
    19: (0.0, 7.9382e-05, -1.6312e-07, -8.4439e-10, -5.2043e-12, 9.4747e-14, -3.9802e-16, 5.8023e-19),
    20: (0.0, 9.039e-05, -5.0593e-07, 1.5511e-09, -1.2019e-11, 8.8554e-14, -3.0403e-16, 3.9255e-19),
    34: (0.0, -1.9458e-05, -4.5035e-08, 2.2329e-10, -7.2439e-13, 1.509e-15, 2.3613e-18, -7.3025e-21),
    35: (0.0, -1.098e-05, -2.4944e-08, 6.7109e-11, 3.9244e-13, -2.953e-15, 9.8048e-18, -1.0669e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (71.35, 3.5, 1.8118),  # 1
    (31.307, 4.5, None),
    (62.073, 3.2, 1.5852),
    (12.344, 34.27, None),
    (274.905, 2.0, 1.8388),  # 5
    (19.301, 5.6, 1.5971),
    (-15.621, 0.95, None),
    (-13.472, 1.5, 1.8118),
    (50.336, 5.83, 1.5971),
    (-22.244, 0.5, None),  # 10
    (94.153, 7.71, 1.4397),
    (-23.34, 28.48, None),
    (56.441, 6.02, 1.8155),
    (-1222.548, 0.5, None),
    (26.686, 7.38, 1.8118),  # 15
    (44.485, 19.75, None),
    (-51.973, 2.0, 1.5912),
    (28.216, 9.36, None),
    (-341.604, 3.0, 1.5181),
    (48.327, 8.43, None),  # 20
    (-330.075, 8.22, 1.8542),
    (-28.872, 0.5, None),
    (26.139, 5.9, 1.7758),
    (69.577, 16.92, None),
    (0.0, 7.49, None),  # 25
    (-19.728, 1.5, 1.7038),
    (27.913, 3.9, 1.5971),
    (-28.95, 3.54, None),
    (-22.342, 1.5, 1.8388),
    (40.198, 6.62, 1.5971),  # 30
    (-26.299, 0.5, None),
    (47.508, 11.13, 1.5971),
    (-34.679, 0.5, None),
    (-110.021, 4.78, 1.7464),
    (-42.937, 2.5, None),  # 35
    (0.0, 32.0, 1.5181),
    (0.0, 2.0, None),
    (0.0, 18.0, 1.8119),
    (0.0, 5.5, None),  # 39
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
