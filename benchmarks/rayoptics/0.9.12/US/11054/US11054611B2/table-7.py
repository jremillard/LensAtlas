"""Miniature camera lens, 6 elements, 3.94 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0016, -0.0022372, 0.022638, -0.073207, 0.19978, -0.36713, 0.4307, -0.30723, 0.1213, -0.020357),
    2: (97.1154, 3.6965e-12, -2.976e-20, 1.4076e-29, -5.7005e-37, 1.1789e-44, -1.3702e-52, 9.0613e-61, -3.1859e-69, 4.6258e-78),
    4: (1.1869, -0.039899, -0.023684, 0.22004, -0.51184, 0.66567, -0.48261, 0.1927, -0.039716, 0.0033058),
    5: (-1.7257, -0.021674, -0.036403, 0.52145, -2.747, 8.9676, -18.378, 22.842, -15.684, 4.536),
    6: (99.0, -0.046849, -0.16596, 1.0844, -5.4492, 15.454, -26.852, 28.043, -16.179, 3.9405),
    7: (-94.798, -0.13769, 0.1326, -0.079077, -1.099, 3.7335, -6.8124, 7.4405, -4.4254, 1.097),
    8: (99.0, -0.28361, 0.34021, -0.48603, 0.32904, 0.33357, -1.8775, 2.9932, -2.038, 0.50435),
    9: (98.9889, -0.27583, 0.35454, -0.77535, 1.6278, -2.421, 2.2521, -1.2242, 0.35562, -0.042738),
    10: (-90.1915, -0.087014, 0.078686, -0.37956, 0.8489, -1.048, 0.76951, -0.34026, 0.083902, -0.0088145),
    11: (-7.3861, -0.12811, 0.21068, -0.4207, 0.53993, -0.39393, 0.16896, -0.042561, 0.005849, -0.00033945),
    12: (-2.7873, -0.15633, 0.0044936, 0.083838, -0.053358, 0.016612, -0.0030451, 0.00033541, -2.062e-05, 5.4491e-07),
    13: (-10.9178, -0.14681, 0.10162, -0.055149, 0.021635, -0.0060439, 0.001149, -0.00014017, 9.8943e-06, -3.066e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5812, 0.7746, 1.55),  # 1
    (13.6559, 0.1115, None),
    (0.0, -0.0813, None),
    (4.6441, 0.2, 1.67),
    (2.4558, 0.3211, None),  # 5
    (-1330.2884, 0.3866, 1.55),
    (-32.4888, 0.1546, None),
    (-92.8808, 0.3291, 1.67),
    (15.791, 0.2861, None),
    (15.6204, 0.6775, 1.55),  # 10
    (-1.2567, 0.229, None),
    (-3.1533, 0.3186, 1.54),
    (1.4328, 0.2425, None),
    (0.0, 0.1101, 1.52),
    (0.0, 0.63, None),  # 15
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
