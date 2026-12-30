"""Miniature camera lens, 7 elements, 4.03 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.3965, -0.0063418, -0.0056284, 0.00041245, -0.0049125, 0.0016688, -9.7437e-05),
    4: (0.2145, -0.002949, 0.014328, -0.033927, 0.015282, 0.0052324, -0.0062989),
    5: (0.4942, 0.0088598, 0.019574, 0.0075414, 0.0019384, 0.00088337, 0.0053131),
    6: (97.9878, -0.10295, 0.083967, 0.063722, -0.24983, 0.27267, -0.097705),
    7: (-13.3484, 0.068622, -0.080925, 0.24971, -0.35454, 0.29038, -0.11816),
    8: (-0.2711, -0.010859, 0.001708, 0.051104, 0.0018242, -0.009975, -0.0085217),
    9: (0.0, -0.017438, -0.013524, -0.023828, 0.00089878, -0.0091488, -0.0005309),
    10: (0.0, 0.0066576, -0.017142, 0.0025956, -0.0056638, -0.0050675, 0.0020086),
    11: (5.1328, -0.01774, -0.064845, -0.038382, 0.043057, -0.01527, 0.0075809),
    12: (1.0556, 0.059711, -0.064016, 0.0052878, 0.0059276, 0.0026254, -0.0011689),
    13: (-44.6756, -0.032252, 0.0087155, -0.00019903, -9.3195e-05, 2.1947e-06, 4.0619e-07),
    14: (-10.851, -0.048739, 0.011685, -0.0013801, -3.246e-05, 2.9013e-05, -2.2785e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6869, 0.526, 1.55),  # 1
    (2.968, 0.0297, None),
    (3.2349, 0.25, 1.67),
    (1.649, 0.1363, None),
    (1.9157, 0.5766, 1.55),  # 5
    (11.7452, 0.1434, None),
    (2.2366, 0.2883, 1.67),
    (2.5973, 0.2085, None),
    (6.6434, 0.2613, 1.54),
    (9.8334, 0.3889, None),  # 10
    (-3.8241, 0.3514, 1.64),
    (-2.9042, 0.557, None),
    (-4.7264, 0.2539, 1.54),
    (6.1933, 0.7343, None),
    (-18.012, -0.03145, None),  # 15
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
