"""Miniature camera lens, 8 elements, 7.7 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.39  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.1317, 0.0015961, -0.0026606, 0.0025783, -0.0023641, 0.0013672, -0.00051825, 0.00012062, -1.5409e-05, 8.1469e-07),
    2: (-0.37975, -0.00053783, -0.0044774, 0.0045109, -0.0039927, 0.0023326, -0.00089295, 0.00020886, -2.5811e-05, 1.2099e-06),
    3: (10.283, -0.0095141, -0.012997, 0.010273, -0.0045078, 0.00086974, 9.6591e-05, -8.7623e-05, 1.8152e-05, -1.4267e-06),
    4: (-15.956, 0.030694, -0.066782, 0.063574, -0.035266, 0.011912, -0.0024108, 0.00027249, -1.4176e-05, 1.4502e-07),
    5: (11.025, 0.030974, -0.066362, 0.063211, -0.034978, 0.011429, -0.0020925, 0.00016333, 5.0082e-06, -1.2258e-06),
    6: (2.6623, -0.0085581, 0.00071165, 0.0004431, -0.00019216, -4.5435e-06, 1.8928e-05, -4.3255e-06, 3.1732e-07, -7.3068e-09),
    7: (38.267, -0.0024403, -0.00013475, 0.0014601, -0.00056179, -2.8292e-05, 8.279e-05, -2.6073e-05, 3.5184e-06, -1.8373e-07),
    8: (7.8694, 0.0014089, -0.0010349, 0.0010499, -0.00030258, -5.7392e-05, 6.0559e-05, -1.6403e-05, 1.9959e-06, -9.5896e-08),
    9: (99.0, 0.0046967, -0.010882, 0.0022815, 0.001273, -0.0011058, 0.00037423, -6.9053e-05, 6.808e-06, -2.8039e-07),
    10: (98.914, 0.0084128, -0.013389, 0.0034806, 0.00029382, -0.00051697, 0.00016927, -2.8119e-05, 2.4321e-06, -8.5814e-08),
    11: (-79.448, 0.0071169, -0.0040658, 0.0010467, -0.00028673, 6.8343e-05, -1.2502e-05, 1.479e-06, -9.8989e-08, 2.8327e-09),
    12: (-34.111, -0.0091639, 0.0032114, -0.0011742, 0.00027269, -4.2878e-05, 4.3887e-06, -2.7804e-07, 9.8294e-09, -1.4622e-10),
    13: (-9.5462, -0.0012371, -9.3285e-05, -7.2719e-05, 1.1205e-05, -1.1856e-06, 9.4728e-08, -4.5374e-09, 9.338e-11, -1.6422e-13),
    14: (6.9724, -0.0013511, -7.1671e-05, -3.5555e-05, 3.3673e-06, -4.1422e-09, -1.1078e-08, 5.456e-10, -1.0566e-11, 7.2453e-14),
    15: (-0.64256, -0.010638, 0.0013365, -9.1541e-05, 8.7244e-06, -6.9861e-07, 3.3474e-08, -9.1379e-10, 1.3291e-11, -8.0449e-14),
    16: (3.5546, -0.0071571, 0.00032527, -1.7407e-06, -4.9882e-07, 1.748e-08, 9.6488e-12, -1.4044e-11, 3.3526e-13, -2.5703e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.33, 0.343, 1.545),  # 1
    (3.808, 0.413, None),
    (7.069, 0.232, 1.6701),
    (6.894, 0.026, None),
    (7.323, 0.937, 1.545),  # 5
    (-11.316, 0.154, None),
    (15.286, 0.26, 1.6701),
    (8.561, 1.003, None),
    (39.752, 0.27, 1.661),
    (27.935, 0.473, None),  # 10
    (7.034, 0.573, 1.661),
    (4.724, 0.604, None),
    (3.514, 1.09, 1.545),
    (15.918, 1.746, None),
    (-4.432, 0.688, 1.545),  # 15
    (14.484, 0.384, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.233, None),  # 18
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
