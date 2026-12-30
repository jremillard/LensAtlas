"""Miniature camera lens, 6 elements, f/2.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.6171, 0.059324, 0.004429, -2.4576e-06, 0.0037748, -0.0015999, 0.00037713, 1.1457e-05, -4.1138e-05, -7.5131e-05),
    2: (-1.2533, 3.7388e-05, -0.00063381, -0.0017545, -0.0025663, -0.0019686, -0.00045341, 0.001247, 1.4535e-12, 5.2187e-12),
    4: (-1.566, 0.078329, 0.091537, -0.59035, 2.6145, -4.9665, 3.6474, 3.8215e-12, 1.0865e-12, 4.5057e-13),
    5: (2.1945, 0.0015225, 0.0081482, 0.075895, -0.51519, 1.1889, -0.87922, 1.9484e-13, 8.3709e-13, 4.2787e-13),
    7: (44.721, 0.0069836, -0.0198, 0.0051304, 0.00088926, 0.0004046, -0.00024947, 3.7806e-07, -4.2042e-07, -7.0945e-07),
    9: (67.0729, -0.051295, 0.00085695, 0.00043635, -7.3517e-06, 2.0703e-06, -7.1883e-06, 7.332e-07, 2.7163e-07, 7.7732e-08),
    10: (3.1248, -0.0082605, -0.00073216, 4.1866e-06, 0.00012931, 1.0348e-05, -5.081e-07, -5.8704e-09, -3.2037e-09, -6.2631e-10),
    11: (-1.3397, 0.036652, 0.0033641, -0.0008065, -3.4091e-05, 5.2483e-07, 5.3276e-07, 3.4165e-08, 3.5466e-09, 9.7224e-11),
    12: (90.6728, -0.0079851, 0.0026587, -0.00084644, 0.00012708, -5.5743e-06, -4.5512e-07, 4.3894e-09, 3.3374e-10, -4.1432e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4766, 1.0067, 1.55),  # 1
    (11.1899, 0.0419, None),
    (4.6833, 0.19, 1.67),
    (1.8778, 0.2705, None),
    (8.42, 0.2638, 1.54),  # 5
    (21.0339, 0.6069, None),
    (-13.6458, 0.4801, 1.64),
    (-4.2446, 0.2417, None),
    (-57.8715, 0.5155, 1.55),
    (-4.6486, 0.2417, None),  # 10
    (-1.459, 0.1512, 1.54),
    (-24.2195, 0.8, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
