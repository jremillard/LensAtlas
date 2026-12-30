"""Miniature camera lens, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-8.038, 0.07067, -0.0797, 0.03339, 0.00722, -0.0491, 0.04654, -0.0186, 0.00318, -0.0002),
    2: (-20.594, -0.0019, -0.1494, 0.20409, -0.2922, 0.37549, -0.3085, 0.14861, -0.0387, 0.0042),
    3: (-0.0908, -0.0339, -0.0641, 0.13679, -0.2821, 0.49215, -0.4815, 0.26054, -0.0746, 0.00881),
    4: (-0.4822, -0.0436, 0.17605, -0.3256, 0.19989, 0.1916, -0.4291, 0.32034, -0.1141, 0.01622),
    5: (-1.1841, -0.1073, 0.25445, -0.4683, 0.49912, -0.2863, 0.05651, 0.03245, -0.0229, 0.00442),
    6: (0.87331, -0.0693, 0.03569, 0.20478, -0.8833, 1.73278, -1.9742, 1.34645, -0.5106, 0.08302),
    7: (-0.4999, -0.0314, 0.01347, -0.2894, 0.97164, -1.7181, 1.79234, -1.1152, 0.38365, -0.0563),
    8: (-1e-06, -0.0273, -0.1177, 0.21199, -0.2544, 0.21565, -0.1264, 0.04694, -0.0093, 0.0007),
    9: (-41.843, 0.16235, -0.3487, 0.40163, -0.3105, 0.13962, -0.027, -0.0038, 0.00264, -0.0003),
    10: (-5.1424, 0.03971, -0.1364, 0.15688, -0.1229, 0.06333, -0.0212, 0.0044, -0.0005, 2.6e-05),
    11: (-2.1666, 0.03558, -0.1809, 0.19853, -0.1438, 0.06411, -0.0173, 0.00275, -0.0002, 9e-06),
    12: (-0.0207, -0.1043, 0.02386, -0.0063, -0.0007, 0.00066, -3e-06, -4e-05, 7.3e-06, -4e-07),
    13: (-0.7948, -0.4128, 0.18634, -0.0516, 0.01005, -0.0015, 0.00016, -1e-05, 6.2e-07, -1e-08),
    14: (-1.3226, -0.3105, 0.17125, -0.0712, 0.02129, -0.0043, 0.00058, -5e-05, 2.3e-06, -5e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.141, 0.481, 1.546),  # 1
    (3.251, 0.11, None),
    (3.253, 0.542, 1.546),
    (-15.773, 0.025, None),
    (8.425, 0.23, 1.679),  # 5
    (3.514, 0.625, None),
    (25.986, 0.296, 1.679),
    (15.894, 0.23, None),
    (3.048, 0.4, 1.546),
    (3.616, 0.29, None),  # 10
    (3.762, 0.4, 1.679),
    (2.792, 0.204, None),
    (1.614, 0.51, 1.537),
    (1.326, 0.196, None),
    (0.0, 0.11, 1.518),  # 15
    (0.0, 0.65, None),  # 16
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
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
