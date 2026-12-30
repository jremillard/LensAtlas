"""Miniature camera lens, 7 elements, 3.77 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-13.7389, 0.17533, -0.26513, 0.314, -0.29342, 0.16546, -0.051477, 0.008054, -0.00045423, -8.6685e-06),
    3: (-16.7731, 0.020231, -0.15049, 0.1831, -0.22081, 0.22421, -0.13529, 0.045161, -0.007799, 0.00054566),
    4: (-14.3234, 0.0046545, -0.097712, 0.09882, -0.13297, 0.22106, -0.16955, 0.053391, -0.0037784, -0.00074273),
    5: (58.202, -0.012072, -0.043975, -0.013234, 0.12963, -0.16283, 0.096821, -0.030718, 0.0050252, -0.00033431),
    6: (51.1981, -0.034881, -0.011755, -0.051663, 0.12807, -0.10727, -0.0079285, 0.070207, -0.039701, 0.0069202),
    7: (-18.7541, 0.068683, -0.045974, -0.061387, 0.27656, -0.48941, 0.5063, -0.3071, 0.10229, -0.014349),
    8: (-99.0, -0.073723, 0.13588, -0.29556, 0.45257, -0.45756, 0.29849, -0.11903, 0.026057, -0.0023835),
    9: (10.789, -0.13343, 0.18031, -0.34407, 0.44929, -0.38326, 0.21213, -0.071984, 0.013469, -0.001059),
    10: (-51.2485, 0.018533, 7.2052e-05, -0.074312, 0.10486, -0.091536, 0.05186, -0.018127, 0.0035212, -0.00028774),
    11: (-46.6828, 0.14515, -0.22412, 0.19858, -0.13582, 0.062641, -0.018374, 0.0032481, -0.00031259, 1.2497e-05),
    12: (98.4798, 0.32671, -0.44295, 0.33447, -0.19172, 0.07591, -0.019039, 0.0028616, -0.00023485, 8.0999e-06),
    13: (-99.0, 0.25732, -0.27228, 0.14251, -0.050119, 0.012698, -0.0023378, 0.00029904, -2.3462e-05, 8.378e-07),
    14: (0.5796, -0.17244, 0.055352, -0.011221, 0.00073287, 3.3411e-05, -7.5735e-06, 4.5155e-07, -1.2252e-08, 1.2975e-10),
    15: (-4.1122, -0.079425, 0.034968, -0.011476, 0.002632, -0.00039302, 3.5898e-05, -1.9173e-06, 5.4835e-08, -6.4733e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1867, None),  # 1
    (2.0051, 0.3867, 1.55),
    (2.621, 0.1409, None),
    (2.7749, 0.467, 1.55),
    (-12.926, 0.1, None),  # 5
    (9.6255, 0.1519, 1.67),
    (2.8665, 0.3755, None),
    (16.6757, 0.3889, 1.65),
    (20.8446, 0.233, None),
    (4.3672, 0.6157, 1.55),  # 10
    (-6.8076, 0.2344, None),
    (-30.4243, 0.3362, 1.65),
    (31.2177, 0.4335, None),
    (2.8824, 0.5523, 1.55),
    (1.286, 0.4064, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.08, None),  # 17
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
