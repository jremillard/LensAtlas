"""Miniature camera lens, 6 elements, 2.83 mm, f/2.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.5773, 0.019118, 0.26043, -0.57266, 0.26291, 0.95445, -1.181),
    2: (-3.154, -0.011098, 0.034045, 0.4467, -1.8677, 0.66948, -0.34243),
    4: (-1.0, -0.28111, 0.48158, -1.048, 0.26168, 0.014432, -1.9141),
    5: (-1.0, -0.33544, 0.39896, -0.35568, -0.66087, 0.69966, 0.11117),
    6: (-15.363, -0.15588, 0.046843, 0.044076, -0.24826, -0.1091, 0.20917),
    7: (2.9818, -0.079314, -0.12746, 0.017528, -0.024544, -0.0027702, -0.020349),
    8: (-1.2769, 0.31356, -0.90072, 1.1181, -0.93951, 0.59864, -0.17233),
    9: (-2.0363, 0.10821, -0.28896, 0.32585, -0.24273, 0.13237, -0.031313),
    10: (0.24292, -0.1645, 0.15187, -0.094156, 0.015424, 0.00061608, -0.00028302),
    11: (-5.0816, -0.040682, -0.017131, 0.10176, -0.086303, 0.026141, -0.0025048),
    12: (-28.514, -0.14083, 0.036818, -0.0060922, 0.0005654, 0.00018511, -3.5519e-05),
    13: (-4.4447, -0.072183, 0.022965, -0.0063101, 0.0011306, -0.00012302, 5.9751e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.997, 0.402, 1.544),  # 1
    (4.184, 0.082, None),
    (0.0, 0.032, None),
    (3.671, 0.24, 1.64),
    (2.674, 0.143, None),  # 5
    (4.319, 0.588, 1.544),
    (-3.222, 0.332, None),
    (-0.782, 0.24, 1.64),
    (-1.531, 0.05, None),
    (3.2, 0.924, 1.544),  # 10
    (-0.799, 0.124, None),
    (3.726, 0.35, 1.544),
    (0.603, 0.7, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.141, None),  # 15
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
