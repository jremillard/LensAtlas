"""Miniature camera lens, 5 elements, 3.81 mm, f/1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.00035385, 0.053073, -0.37841, 1.8306, -5.4898, 10.191, -11.441, 7.1016, -1.8867),
    2: (0.0, -0.1143, 0.019523, 1.0447, -6.1942, 20.99, -43.818, 54.33, -36.459, 10.113),
    3: (0.0, -0.13682, 0.35085, -0.12814, 0.6908, -7.7104, 27.827, -49.74, 45.286, -16.751),
    4: (0.0, -0.042626, 0.4403, -1.5125, 10.409, -48.319, 133.53, -215.17, 187.7, -68.093),
    5: (0.0, -0.2286, -0.058566, 0.90843, -8.2374, 38.272, -106.03, 172.63, -153.13, 57.436),
    6: (0.0, -0.16359, -0.041448, -0.11219, 0.77608, -2.6143, 4.8688, -5.1375, 2.8593, -0.62796),
    7: (0.0, 0.016176, -0.13801, 0.24663, -0.34715, 0.33284, -0.21692, 0.08929, -0.020142, 0.0018666),
    8: (-2.2305, 0.088639, -0.13168, 0.12309, -0.020848, -0.035587, 0.026262, -0.0080071, 0.0011877, -7.0349e-05),
    9: (0.0, -0.097338, -0.046386, 0.15029, -0.10202, 0.037, -0.0081781, 0.0011122, -8.6201e-05, 2.9344e-06),
    10: (-1.0, -0.23669, 0.15095, -0.078105, 0.030807, -0.0089196, 0.0017896, -0.00023411, 1.7998e-05, -6.1552e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3392, 0.6094, 1.55),  # 1
    (5.6789, 0.0811, None),
    (-50.0, 0.23, 1.67),
    (4.9917, 0.2954, None),
    (72.6, 0.3782, 1.55),  # 5
    (-16.7209, 0.5229, None),
    (-14.7391, 0.5377, 1.55),
    (-1.6588, 0.4875, None),
    (-2.4232, 0.3082, 1.54),
    (2.3905, 0.3126, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.3869, None),  # 12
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
