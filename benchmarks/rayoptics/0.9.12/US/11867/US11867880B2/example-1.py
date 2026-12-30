"""Miniature camera lens, 7 elements, 6.3 mm, f/1.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0399, -0.003022, 0.0092235, -0.015861, 0.016849, -0.011336, 0.0048219, -0.0012566, 0.00018157, -1.1159e-05),
    2: (-18.8854, 1.9294e-05, -0.0034576, 0.0055306, -0.011064, 0.012067, -0.0074599, 0.0026693, -0.00050784, 3.9251e-05),
    3: (-18.5543, -0.0019503, -0.0048855, 0.020768, -0.034014, 0.032583, -0.018605, 0.00628, -0.0011389, 8.4773e-05),
    4: (-0.6006, 0.0026101, 0.02747, -0.074948, 0.13224, -0.14146, 0.093432, -0.037244, 0.0082424, -0.00077661),
    5: (69.7503, -0.02345, 0.042966, -0.1254, 0.205, -0.20705, 0.12958, -0.048909, 0.01023, -0.00091406),
    6: (98.9972, -0.020464, -0.0036617, 0.025038, -0.052539, 0.057373, -0.036232, 0.013364, -0.0026184, 0.00020574),
    7: (99.0, -0.027628, 0.0025506, -0.0025543, -0.0011467, 0.004033, -0.0034962, 0.0015334, -0.00031522, 2.3759e-05),
    8: (-99.0, -0.023046, -0.0025849, 0.0092377, -0.020138, 0.021195, -0.012993, 0.0047069, -0.00093637, 7.9469e-05),
    9: (-15.8331, -0.01607, -0.020231, 0.04203, -0.050519, 0.036087, -0.016073, 0.004329, -0.00064445, 4.0605e-05),
    10: (40.6615, -0.034359, 0.0081982, -0.0050607, 0.0032013, -0.0013997, 0.0003546, -4.9198e-05, 3.4896e-06, -9.9466e-08),
    11: (-6.057, -0.0099872, -0.0093831, 0.0015113, 0.00014595, -9.9888e-05, 2.0313e-05, -2.144e-06, 1.1528e-07, -2.4916e-09),
    12: (-99.0, 0.018807, -0.013402, 0.001842, 0.0002018, -9.0305e-05, 1.1709e-05, -7.5907e-07, 2.4588e-08, -3.0839e-10),
    13: (-3.4418, -0.011954, -0.0070092, 0.0039827, -0.00079494, 8.7294e-05, -5.8046e-06, 2.3385e-07, -5.2718e-09, 5.115e-11),
    14: (11.0359, -0.0093676, 0.0043961, 0.0018465, -0.00033119, 3.394e-05, -2.133e-06, 8.1703e-08, -1.7523e-09, 1.6104e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.3773, 1.0, 1.55),  # 1
    (5.9879, 0.0706, None),
    (8.4322, 0.3, 1.68),
    (6.1929, 0.3698, None),
    (14.481, 0.3, 1.68),  # 5
    (16.4307, 0.2001, None),
    (25.0184, 0.4295, 1.55),
    (-79.9173, 0.6, None),
    (31.4558, 0.51, 1.57),
    (34.7354, 0.4405, None),  # 10
    (6.2312, 0.61, 1.55),
    (-42.4187, 0.9128, None),
    (-2.3722, 0.55, 1.54),
    (17.5578, 0.195, None),
    (0.0, 0.21, 1.51),  # 15
    (0.0, 0.3817, None),  # 16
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
