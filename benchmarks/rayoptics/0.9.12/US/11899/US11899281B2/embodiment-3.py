"""Wide-angle lens, 7 elements, 4.32 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-99.0, 0.0068895, 0.0083236, -0.0039403, 0.00097288, -0.00012932, 0.0, 0.0, 0.0, 0.0),
    2: (-87.9609, 0.024088, 0.0006455, 0.0008943, -0.00084803, 0.00016603, 0.0, 0.0, 0.0, 0.0),
    3: (-0.4662, 0.0080448, -0.015217, 0.02066, -0.027236, 0.021442, -0.010162, 0.0022252, 0.0, 0.0),
    4: (-51.1813, 0.028167, -0.066379, 0.076572, -0.071036, 0.038855, -0.010374, 0.0015386, 0.0, 0.0),
    6: (-99.0, -0.025704, -0.022422, 0.02385, -0.031176, 0.019984, -0.0047465, -0.00083373, 0.00056374, 0.0),
    7: (11.8201, -0.027884, -0.010398, -0.0028969, 0.018812, -0.031412, 0.026811, -0.011605, 0.0019923, 0.0),
    8: (2.4686, -0.076978, 0.088793, -0.29208, 0.56109, -0.67109, 0.51636, -0.24735, 0.066651, -0.0076452),
    9: (6.4245, -0.097063, 0.17082, -0.28463, 0.29916, -0.20266, 0.089209, -0.024721, 0.0039085, -0.00026492),
    10: (19.3572, -0.12912, 0.2965, -0.34518, 0.24868, -0.117, 0.036074, -0.0070427, 0.00078837, -3.8357e-05),
    11: (-2.4058, -0.044101, 0.098443, -0.10087, 0.057391, -0.019473, 0.0040549, -0.00050607, 3.4306e-05, -9.4881e-07),
    12: (-74.5173, 0.11848, -0.086004, 0.028621, -0.0055671, 0.0005735, -2.0445e-05, -9.626e-07, 6.998e-08, 1.6908e-10),
    13: (0.076, 0.088266, -0.075017, 0.02822, -0.0068249, 0.0011088, -0.0001201, 8.2999e-06, -3.2953e-07, 5.6905e-09),
    14: (-7.9545, -0.058573, -0.022844, 0.015067, -0.0035212, 0.00045986, -3.6572e-05, 1.7635e-06, -4.7519e-08, 5.5006e-10),
    15: (-3.6513, -0.058072, 0.0088376, -0.00021773, -0.0001079, 1.6661e-05, -1.1967e-06, 4.8143e-08, -1.046e-09, 9.5882e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-197.7834, 0.2623, 1.65),  # 1
    (-24.2856, 0.04, None),
    (2.7569, 0.4989, 1.55),
    (4.8422, 0.1224, None),
    (0.0, 0.2201, None),  # 5
    (34.1445, 0.5636, 1.55),
    (-5.0782, 0.4318, None),
    (-3.2219, 0.406, 1.68),
    (-8.0582, 0.2974, None),
    (-9.3512, 0.7202, 1.55),  # 10
    (-2.0357, 0.0656, None),
    (9.7953, 0.519, 1.67),
    (6.6247, 0.4795, None),
    (1.464, 0.4504, 1.53),
    (0.9384, 0.7941, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.3673, None),  # 17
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
