"""Miniature camera lens, 7 elements, 4.02 mm, f/1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.4783, -0.0094753, -0.0081446, 0.00078437, -0.004676, 0.0017082, -0.00011094, 0.0, 0.0, 0.0),
    2: (-0.56, -0.0043517, -0.00049353, -0.00048205, -5.9158e-05, -2.7371e-05, -4.0943e-05, -4.0882e-05, -1.4031e-05, 1.6286e-05),
    3: (-0.175, -0.0015228, 0.0013947, 0.0010852, 0.00047664, 0.00021245, 0.00010641, 3.9979e-05, -9.0008e-06, -4.168e-05),
    4: (0.1839, -0.0047173, 0.01514, -0.034241, 0.014478, 0.0057445, -0.0035432, 0.00028462, 1.62e-11, 1.5894e-12),
    5: (0.4872, 0.014701, 0.013909, 0.0027558, 0.00095856, -0.0012997, 0.0008056, -0.00059269, -4.793e-12, -1.337e-12),
    6: (99.0, -0.092324, 0.094445, 0.056915, -0.26374, 0.26846, -0.097705, -9.9425e-12, 1.1256e-11, -2.0018e-12),
    7: (-24.7401, 0.041203, -0.095334, 0.2582, -0.34394, 0.26993, -0.11816, 8.739e-13, 7.8758e-12, -1.4279e-12),
    8: (-4.3429, -0.028721, 0.011958, 0.036471, -0.012805, -0.0074046, -0.0085217, -5.0774e-12, 5.1856e-13, -5.298e-14),
    9: (13.8631, -0.0098594, -0.035243, -0.020997, 0.011688, -0.021159, -0.0005309, 6.5384e-12, -5.2464e-12, 7.8567e-13),
    10: (0.0, 0.023873, -0.026355, 0.00098982, -0.007505, -0.0052197, 0.0048011, 0.0, 0.0, 0.0),
    11: (5.968, 0.035498, -0.045602, -0.030561, 0.048086, -0.015816, 0.0035447, 0.0, 0.0, 0.0),
    12: (0.9802, 0.095155, -0.05688, 0.0050455, 0.0051527, 0.0024634, -0.0011393, 0.0, 0.0, 0.0),
    13: (-1.3879, -0.021186, 0.0089298, -0.00019576, -0.00010669, 1.9677e-07, 3.2223e-07, 0.0, 0.0, 0.0),
    14: (-99.0, -0.045024, 0.0094345, -0.001035, -0.00010993, 2.29e-05, -1.4192e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7856, 0.4361, 1.55),  # 1
    (2.7234, 0.0863, None),
    (2.7259, 0.25, 1.67),
    (1.6645, 0.0981, None),
    (1.9164, 0.7046, 1.55),  # 5
    (13.9721, 0.1331, None),
    (2.732, 0.2816, 1.67),
    (2.8948, 0.2636, None),
    (7.1426, 0.2749, 1.54),
    (252.512, 0.3833, None),  # 10
    (-3.4169, 0.3378, 1.64),
    (-2.373, 0.5385, None),
    (-3.158, 0.25, 1.54),
    (3.8652, 0.6621, None),
    (-17.2056, -0.000477, None),  # 15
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
