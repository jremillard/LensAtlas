"""Miniature camera lens, 8 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.046  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    7: (-10.6809, -0.0012499, 5.452e-05, -2.5913e-06, -5.8605e-10, 3.3617e-09, -7.9402e-11, 2.3266e-13),
    8: (-1.1141, 0.00043187, -1.7301e-05, 4.7686e-07, -8.6265e-09, 8.5687e-11, -3.5028e-13, -2.8881e-17),
    9: (0.6259, -0.0027879, 0.0013347, -0.0016161, -0.00048362, 9.8651e-05, 8.8125e-05, -2.9934e-05),
    10: (-5.7268, -0.0064085, -0.0083078, 0.00036193, 0.00011723, -5.5647e-05, -2.3557e-05, 1.0376e-05),
    11: (1.1729, -0.01373, -0.0038986, -0.00069724, -0.00024727, 0.00011841, -3.3259e-06, -2.4952e-05),
    12: (-9.927, -0.0017317, 0.0025008, 7.5702e-05, -8.4228e-05, -4.0086e-05, -6.176e-06, 1.5814e-06),
    13: (3.6819, 0.010219, -0.0015569, -0.00022327, 4.3297e-07, 7.402e-06, 9.3499e-07, -3.8732e-07),
    14: (-3.4326, 0.011117, 0.001611, -0.00046525, -1.2371e-05, 3.4324e-06, 5.837e-07, -2.3495e-08),
    15: (0.0, -0.0042058, 0.00054013, 0.00011981, -4.4502e-06, -1.2977e-07, 7.2771e-09, -7.9227e-09),
    16: (-20.2715, -0.013492, -0.0010225, 0.00017097, 1.7971e-05, 7.9284e-07, -9.4129e-08, -2.559e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (30.73, 2.5, 1.806),  # 1
    (12.87858, 5.383, None),
    (16.98542, 1.734, 1.804),
    (7.13069, 5.372, None),
    (88.50505, 1.251, 1.64),  # 5
    (6.560419, 4.146, None),
    (-6.76256, 15.174, 1.544),
    (-6.08369, 10.299, None),
    (4.510926, 1.767, 1.589),
    (-4.13438, 0.772, None),  # 10
    (-2.80403, 0.396, 1.642),
    (4.123589, 0.254, None),
    (6.31451, 1.634, 1.544),
    (-3.98513, 0.815, None),
    (-51.5461, 1.232, 1.544),  # 15
    (-3.4705, 0.94, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
