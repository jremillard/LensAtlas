"""Miniature camera lens, 7 elements, 5.13 mm, f/1.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.6985, -0.020854, -0.00080831, -0.0018132, 0.0035659, -0.0033938, 0.0016956, -0.00046598, 6.8603e-05, -4.2617e-06),
    2: (-0.6304, -0.045213, -0.0016654, -0.0084747, 0.014444, -0.010938, 0.0050068, -0.0013733, 0.0002063, -1.2932e-05),
    3: (-0.0046, -0.019475, -0.0098157, 0.00054764, 0.0017902, -0.00082825, 0.0004428, -0.00019156, 3.8828e-05, -2.7304e-06),
    4: (76.3747, -0.0066542, 0.010419, -0.024851, 0.0216, -0.010377, 0.002863, -0.00041673, 2.1504e-05, 7.5462e-07),
    5: (0.0032, -0.057219, 0.029099, -0.031499, 0.025872, -0.014104, 0.0049552, -0.0011074, 0.00014932, -9.4859e-06),
    6: (0.0001, -0.063383, 0.024119, -0.016676, 0.0085313, -0.0026121, 3.2208e-05, 0.00024377, -6.8724e-05, 6.0634e-06),
    7: (-99.0, -0.015641, 0.0089206, -0.015147, 0.013898, -0.0075457, 0.0020576, -0.0001332, -6.121e-05, 1.0528e-05),
    8: (-0.9198, -0.035153, -0.0012177, 0.014659, -0.015921, 0.011818, -0.0058374, 0.0017243, -0.00027423, 1.8034e-05),
    9: (-0.9953, 0.034563, -0.040932, 0.038945, -0.016231, 0.0025313, 0.00047075, -0.00026517, 4.1745e-05, -2.3479e-06),
    10: (-0.7299, -0.0072687, -0.0085894, 0.018032, -0.011441, 0.0042435, -0.0010045, 0.00015485, -1.4286e-05, 5.8681e-07),
    11: (-1.4593, -0.042774, 0.015011, -0.0061897, 0.0012963, -9.0532e-05, -2.0454e-05, 5.2791e-06, -4.4627e-07, 1.3296e-08),
    12: (-1.4838, 0.0077804, -0.0089827, 0.0017557, -0.00014641, -8.203e-06, 3.6874e-06, -4.3428e-07, 2.4087e-08, -5.2483e-10),
    13: (-1.0995, -0.11016, 0.028309, -0.0062644, 0.0012234, -0.00018003, 1.8213e-05, -1.1954e-06, 4.5732e-08, -7.6776e-10),
    14: (-1.0071, -0.12453, 0.040103, -0.011142, 0.0023196, -0.00034118, 3.3336e-05, -2.0168e-06, 6.7662e-08, -9.5736e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.2239, 0.3342, 1.57),  # 1
    (2.965, 0.1922, None),
    (3.1571, 0.8585, 1.55),
    (-21.1793, 0.05, None),
    (2.9538, 0.3025, 1.68),  # 5
    (2.0586, 0.6241, None),
    (-1403.4309, 0.8827, 1.55),
    (-4.6648, 0.2348, None),
    (-2.0969, 0.4908, 1.68),
    (-3.1123, 0.0868, None),  # 10
    (2.0451, 0.6522, 1.55),
    (2.7722, 0.9198, None),
    (2.307, 0.5303, 1.54),
    (1.581, 0.4321, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.4989, None),  # 16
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
