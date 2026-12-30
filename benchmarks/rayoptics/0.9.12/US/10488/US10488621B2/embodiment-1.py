"""Miniature camera lens, 7 elements, 4.078 mm, f/1.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.13135, 0.011174, 0.0053674, -0.0019278, 0.0012079, 0.0015484, 0.00043912, -0.00073001),
    2: (-99.997, -0.0040365, -0.0015322, 0.0045987, 0.00031128, -0.0031235, -0.00065792, 0.00092802),
    3: (-34.27, -0.026513, -0.0014725, 0.0063218, -0.0018566, 0.0019965, 4.2981e-05, 0.00033667),
    4: (-4.7032, -0.0062052, -0.0034146, 0.0073302, 0.0011016, -0.00092851, -0.0011556, 0.0061566),
    5: (14.745, 0.0075077, -0.042239, -0.024683, 0.0035036, 0.0085488, -0.0023918, 0.0012804),
    6: (24.721, -0.0074785, -0.034412, -0.0049872, 0.0044136, 0.0030872, 0.00051351, -0.0017365),
    7: (-4.9986, -0.06702, 0.011825, 0.0042951, -0.00016698, -0.00035982, -4.6589e-05, 1.3035e-05),
    8: (98.686, -0.056117, 0.0057465, 0.0014179, -0.00017389, 0.00013702, 0.00020886, 1.4329e-05),
    9: (-100.01, -0.028086, 0.0029819, 0.0016598, -0.0011903, -9.5386e-05, 3.3575e-05, 1.5479e-07),
    10: (-3.3817, -0.052101, 0.017946, -0.00026702, -0.00019895, -4.671e-05, 4.1952e-06, -2.6766e-06),
    11: (2.8016, -0.012605, 0.00023949, 5.4775e-05, -1.2211e-05, -1.2886e-06, 9.4551e-07, 3.7716e-07),
    12: (-37.461, -0.011857, 0.00020528, 4.4212e-05, 3.418e-06, -1.0238e-06, -9.6006e-08, 5.6795e-08),
    13: (-0.18882, 0.0026597, 0.0026156, 2.5111e-05, -1.5107e-05, -8.1786e-07, 1.8088e-08, 1.1967e-08),
    14: (-14.107, -0.022512, 0.0035071, -0.00049303, 1.885e-05, 9.4375e-07, 1.2375e-08, -5.3772e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.915, 0.687, 1.5441),  # 1
    (8.292, 0.033, None),
    (5.206, 0.227, 1.651),
    (3.342, 0.508, None),
    (-4.958, 0.21, 1.6422),  # 5
    (-9.07, 0.033, None),
    (7.132, 0.28, 1.8468),
    (22.349, 0.602, None),
    (-15.144, 0.778, 1.5352),
    (-1.322, 0.033, None),  # 10
    (-5.559, 0.4, 1.5855),
    (-10.027, 0.382, None),
    (-2.963, 0.299, 1.5352),
    (2.299, 0.5, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.19, None),  # 16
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
