"""Camera lens, 8 elements, 3.9 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1288, -0.01281, 0.003753, -0.02748, 0.027024, -0.00935, -0.0141, 0.016633, -0.00682, 0.001035),
    2: (28.9758, -0.04491, -0.02101, 0.18071, -0.46625, 0.70588, -0.66255, 0.37771, -0.11978, 0.01623),
    3: (-99.0, -0.05337, 0.071669, -0.00637, -0.18554, 0.52613, -0.78913, 0.67978, -0.31787, 0.063041),
    4: (-23.3995, 0.014814, -0.19408, 0.6954, -2.944, 7.6816, -11.556, 10.069, -4.7583, 0.94863),
    5: (-19.9548, 0.046192, -0.19492, 0.55552, -2.953, 8.7412, -13.947, 12.624, -6.1555, 1.2583),
    6: (0.8729, -0.01081, -0.10047, 0.7978, -3.4857, 8.5119, -12.051, 9.9499, -4.4005, 0.79668),
    7: (70.067, -0.10619, 0.14868, -0.96995, 3.5809, -8.7695, 13.705, -13.17, 7.1646, -1.6817),
    8: (65.638, -0.20752, 0.14012, -0.27974, 0.36432, -0.38217, 0.45132, -0.52573, 0.39718, -0.12714),
    9: (9.4624, -0.27649, 0.34215, -1.3004, 2.9605, -4.0024, 2.8676, -0.59364, -0.44482, 0.20892),
    10: (6.5359, -0.15356, 0.12677, -0.14453, -0.40713, 1.5763, -2.4146, 1.9632, -0.83514, 0.14705),
    11: (60.0963, -0.18947, 0.26776, -0.10345, -0.60654, 1.379, -1.4668, 0.84839, -0.25455, 0.031119),
    12: (-99.0, -0.20787, 0.12211, 0.15378, -0.65264, 0.98613, -0.83278, 0.40496, -0.10491, 0.011187),
    13: (32.3567, 0.011424, -0.15693, 0.1684, -0.13634, 0.074135, -0.02213, -0.00329, 0.004451, -0.00084),
    14: (-21.295, -0.06554, 0.24689, -0.58427, 0.76178, -0.58569, 0.27177, -0.07493, 0.01133, -0.00073),
    15: (-1.1194, -0.1928, 0.051193, 0.016522, 0.004569, -0.01055, 0.004337, -0.00084, 8.06e-05, -3.1e-06),
    16: (-10.9739, -0.14306, 0.091652, -0.04305, 0.014437, -0.00342, 0.000534, -5e-05, 2.53e-06, -5.8e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8456, 0.6537, 1.55),  # 1
    (13.4064, 0.162, None),
    (-491.801, 0.235, 1.67),
    (9.4386, 0.035, None),
    (5.3846, 0.23, 1.67),  # 5
    (3.9481, 0.2115, None),
    (9.9285, 0.3904, 1.55),
    (-9.9856, 0.1026, None),
    (13.3921, 0.2316, 1.67),
    (9.0399, 0.1756, None),  # 10
    (22.508, 0.25, 1.67),
    (11.888, 0.2219, None),
    (9.7507, 0.3648, 1.55),
    (-2.0485, 0.3749, None),
    (-3.3846, 0.3269, 1.54),  # 15
    (1.7505, 0.2506, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.5034, None),  # 18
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
