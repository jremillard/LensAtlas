"""Miniature camera lens, 7 elements, 5.17 mm, f/1.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-1.092, -0.031247, 0.0063397, -0.0157, 0.01944, -0.01397, 0.0061206, -0.0016004, 0.0002298, -1.3982e-05),
    3: (-0.6865, -0.043358, 0.011003, -0.037438, 0.046864, -0.033843, 0.015426, -0.00429, 0.00066027, -4.3026e-05),
    4: (0.3237, -0.010454, 0.0064656, -0.026398, 0.029357, -0.019512, 0.0083473, -0.0021911, 0.00031643, -1.9069e-05),
    5: (-99.0, -0.10021, 0.14072, -0.15291, 0.11671, -0.061697, 0.021885, -0.0049229, 0.00062971, -3.4598e-05),
    6: (-0.1535, -0.12374, 0.096847, -0.086298, 0.056124, -0.025543, 0.0080323, -0.0016662, 0.00020293, -1.0798e-05),
    7: (0.0182, -0.049813, -0.014078, 0.043815, -0.054461, 0.04063, -0.019004, 0.0054437, -0.00087556, 6.0572e-05),
    8: (84.7944, -0.0084034, 0.00022512, -0.0049459, 0.006923, -0.0060689, 0.0029181, -0.00081127, 0.00011678, -5.8404e-06),
    9: (-0.9316, -0.034234, 0.02496, -0.039628, 0.035255, -0.016177, 0.00367, -0.00027545, -3.4009e-05, 5.4685e-06),
    10: (-0.9218, 0.027841, 0.00017689, -0.029707, 0.038902, -0.023115, 0.0078026, -0.0015453, 0.00016764, -7.7075e-06),
    11: (-0.6276, -0.012884, 0.012185, -0.0067842, 0.0042318, -0.0018718, 0.00055417, -0.00010113, 1.0128e-05, -4.26e-07),
    12: (-1.4146, -0.034509, 0.015048, -0.012067, 0.0052783, -0.0014737, 0.00026454, -2.9587e-05, 1.8951e-06, -5.3259e-08),
    13: (-1.3387, 0.015739, -0.013967, 0.0012949, 0.00082027, -0.00036186, 7.165e-05, -7.7783e-06, 4.397e-07, -1.0055e-08),
    14: (-0.9453, -0.14242, 0.035075, -0.0058669, 0.00064787, -2.2057e-06, -1.04e-05, 1.3039e-06, -6.6168e-08, 1.2471e-09),
    15: (-0.9515, -0.15815, 0.051016, -0.013496, 0.0026162, -0.00035429, 3.2304e-05, -1.8709e-06, 6.1607e-08, -8.7271e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.2225, None),  # 1
    (2.9465, 0.28, 1.57),
    (2.2802, 0.1363, None),
    (2.815, 0.9455, 1.55),
    (34.6981, 0.103, None),  # 5
    (2.1333, 0.2708, 1.68),
    (2.0368, 0.6965, None),
    (-46.3541, 0.9188, 1.55),
    (-3.8589, 0.1253, None),
    (-2.0792, 0.5884, 1.68),  # 10
    (-3.2904, 0.05, None),
    (2.0241, 0.4996, 1.55),
    (2.626, 0.7819, None),
    (2.1306, 0.4549, 1.54),
    (1.4543, 0.3849, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.84, None),  # 17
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
