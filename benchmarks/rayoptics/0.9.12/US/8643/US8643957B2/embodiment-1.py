"""Miniature camera lens, 6 elements, 2.79 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.62064, -0.0029608, 0.037665, -0.045767, -0.49839, 2.0282, -3.6199),
    3: (-9.9561, -0.18309, 0.45425, -0.77023, -0.79717, 0.66948, -0.34242),
    4: (-6.5676, -0.32911, 0.59504, -0.89569, -0.27979, 0.014441, -1.9141),
    5: (-8.0737, -0.17576, 0.30653, -0.42416, 0.0015299, -0.29656, 0.12347),
    6: (-1.3337, -0.14804, -0.021157, 0.075048, -0.14045, -0.16712, 0.021664),
    7: (-22.546, -0.032845, -0.17725, 0.036802, -0.010044, -0.011397, 0.026843),
    8: (-2.1428, 0.3814, -0.8552, 1.1576, -0.91411, 0.59578, -0.22679),
    9: (-3.2913, 0.15773, -0.26508, 0.33332, -0.23855, 0.133, -0.036577),
    10: (-0.22625, -0.17199, 0.18244, -0.091689, 0.012349, 0.00067585, 5.7344e-05),
    11: (-6.4754, -0.034326, 0.005486, 0.10442, -0.086537, 0.025923, -0.0027594),
    12: (-10.636, -0.11205, 0.032206, -0.0057945, 0.00041627, 0.00012805, -2.0075e-05),
    13: (-4.3436, -0.088015, 0.028413, -0.0069472, 0.001007, -0.0001352, 1.178e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.07, None),  # 1
    (1.995, 0.325, 1.544),
    (3.426, 0.092, None),
    (1.87, 0.24, 1.64),
    (1.605, 0.162, None),  # 5
    (2.913, 0.535, 1.544),
    (-3.622, 0.244, None),
    (-0.596, 0.24, 1.64),
    (-1.036, 0.05, None),
    (4.902, 0.61, 1.544),  # 10
    (-1.029, 0.05, None),
    (1.677, 0.4, 1.544),
    (0.655, 0.5, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.529, None),  # 15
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
