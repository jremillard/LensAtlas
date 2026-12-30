"""Telephoto lens, 10 elements, 22 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.135588, -3.5075e-05, -3.1964e-06, -3.2171e-08, -7.8129e-09),
    2: (1.0, 5.4199e-05, 2.6258e-06, 5.3927e-08, 1.1323e-08),
    3: (-0.428754, -6.8908e-05, -2.9139e-06, 3.8944e-08, 6.7858e-09),
    4: (-3.766372, 1.616e-05, -1.3412e-06, -1.8252e-07, -3.9095e-09),
    5: (9.98223, 3.3026e-05, 2.7856e-06, 7.7578e-08, -1.5354e-08),
    6: (-0.964325, -7.8831e-05, -1.1402e-05, -7.2424e-07, -2.1046e-08),
    7: (0.57437, 0.00014337, 1.7177e-05, 8.7534e-07, 4.8366e-08),
    8: (0.666944, -6.0621e-05, -1.8674e-05, -1.1538e-06, 6.2239e-08),
    9: (-1.0, -0.00020158, -4.8077e-06, 3.5076e-07, 3.9082e-08),
    10: (1.0, 0.00036546, 8.2981e-06, -1.0596e-06, -6.7867e-07),
    11: (-1.0, -0.00060451, -5.328e-05, -5.7062e-06, -5.1526e-07),
    12: (0.258729, 0.00041381, 2.1026e-05, 1.3982e-05, 1.8849e-06),
    13: (0.437304, 0.0014147, 0.00026157, 1.8827e-05, 6.8227e-06),
    14: (-1.0, -0.00011906, 1.7659e-05, -1.5897e-05, -8.9455e-06),
    15: (-8.768314, -0.0016313, -0.00037427, -2.2092e-05, 5.0893e-06),
    16: (0.030141, 0.0035, 0.00038079, -6.6759e-05, 5.5977e-05),
    17: (-0.318012, 0.0024608, -0.00018508, 4.152e-05, 9.1261e-06),
    18: (1.0, -0.0011231, 0.00015674, 3.5164e-05, -3.3179e-06),
    19: (8.991946, -0.0046587, 7.7953e-06, 2.8575e-05, -1.3427e-06),
    20: (-10.0, -0.0070909, 0.00038742, -4.8396e-06, 5.1677e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.46503, 1.5, 1.5348),  # 1
    (26.4197, 0.2, None),
    (6.91812, 1.235, 1.5348),
    (-44.33918, 0.245, None),
    (-77.77371, 0.4, 1.673288),  # 5
    (6.63763, 0.416, None),
    (8.85506, 0.792, 1.555072),
    (32.60765, 0.275, None),
    (115.10139, 0.4, 1.628275),
    (10.73184, 0.256, None),  # 10
    (11.57188, 0.4, 1.740001),
    (4.47794, 0.513, None),
    (3.61841, 1.135, 1.5348),
    (-195.38166, 0.4, None),
    (-16.00408, 0.4, 1.804781),  # 15
    (7.48475, 3.783, None),
    (-2.89719, 0.4, 1.5441),
    (-12.70319, 0.827, None),
    (11.65966, 1.411, 1.846663),
    (-11.34606, 1.0, None),  # 20
    (0.0, 0.11, 1.5168),
    (0.0, 0.4, None),  # 22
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
