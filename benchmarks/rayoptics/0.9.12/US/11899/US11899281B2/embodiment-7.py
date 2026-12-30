"""Wide-angle lens, 7 elements, 4.45 mm, f/1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (98.101, 0.012063, 0.0020476, -0.0015965, 0.00055889, -8.9715e-05, 0.0, 0.0, 0.0, 0.0),
    2: (-98.1564, 0.027714, -0.0034572, 0.0012893, 6.6993e-05, -9.0553e-05, 0.0, 0.0, 0.0, 0.0),
    3: (-0.4531, 0.0033348, -0.013662, 0.026028, -0.039866, 0.035096, -0.016481, 0.0032493, 0.0, 0.0),
    4: (-51.8357, 0.027996, -0.067856, 0.080037, -0.081854, 0.058855, -0.025123, 0.0053075, 0.0, 0.0),
    6: (-23.1466, -0.025919, -0.016294, 0.015143, -0.032473, 0.045499, -0.040256, 0.020106, -0.0041576, 0.0),
    7: (11.556, -0.029674, -0.0029358, -0.01833, 0.032897, -0.034786, 0.022959, -0.0083499, 0.0012484, 0.0),
    8: (2.6732, -0.077419, 0.085639, -0.25633, 0.45873, -0.53729, 0.41327, -0.19769, 0.052792, -0.0059535),
    9: (9.6063, -0.080304, 0.11155, -0.15086, 0.1319, -0.076824, 0.029676, -0.0072388, 0.0009928, -5.5648e-05),
    10: (19.1112, -0.095694, 0.15599, -0.12859, 0.064979, -0.020864, 0.004067, -0.00041391, 9.5485e-06, 1.2246e-06),
    11: (-2.4378, -0.0021981, 0.0033007, 0.0011838, -0.0054673, 0.0045416, -0.0018058, 0.00038912, -4.3878e-05, 2.0341e-06),
    12: (73.9504, 0.10786, -0.070077, 0.022766, -0.0051698, 0.00094828, -0.00015618, 2.0078e-05, -1.5435e-06, 5.0095e-08),
    13: (-0.0087, 0.070185, -0.0566, 0.019899, -0.004541, 0.00069967, -7.1877e-05, 4.7052e-06, -1.769e-07, 2.8965e-09),
    14: (-7.3627, -0.037231, -0.015811, 0.0080772, -0.0015507, 0.00016724, -1.0979e-05, 4.3621e-07, -9.6652e-09, 9.1816e-11),
    15: (-3.4997, -0.047276, 0.0065981, -0.00035499, 3.8565e-06, -1.3905e-06, 2.9717e-07, -2.179e-08, 7.1514e-10, -8.9888e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-715.5514, 0.3975, 1.65),  # 1
    (-37.2247, 0.04, None),
    (2.7141, 0.5126, 1.55),
    (4.7071, 0.1258, None),
    (0.0, 0.2317, None),  # 5
    (24.7795, 0.5966, 1.55),
    (-5.0608, 0.4254, None),
    (-3.177, 0.4735, 1.68),
    (-8.5087, 0.3324, None),
    (-9.8753, 0.905, 1.55),  # 10
    (-1.5455, 0.051, None),
    (-47.1921, 0.6241, 1.67),
    (6.4497, 0.3587, None),
    (1.7542, 0.5081, 1.53),
    (1.0637, 0.8123, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.3848, None),  # 17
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
