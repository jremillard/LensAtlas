"""Projection lens, 30 elements, 7.967 mm, f/2.494. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 48
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (5.9118, 3.098e-06, -1.0995e-09, 4.9448e-13, -1.7938e-17, 0.0),
    34: (0.0, 1.8692e-05, -2.9757e-08, 4.1597e-11, -4.1096e-14, 1.7008e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (110.211, 7.9, 1.70154),  # 1
    (61.662, 14.014, None),
    (91.619, 5.7, 1.834),
    (43.595, 13.724, None),
    (178.863, 9.0, 1.83404),  # 5
    (36.274, 17.627, None),
    (1408.262, 2.9, 1.834),
    (47.851, 19.837, None),
    (-32.235, 3.088, 1.84666),
    (-152.555, 9.253, None),  # 10
    (-62.063, 9.318, 1.91082),
    (-48.672, 0.954, None),
    (-277.852, 14.45, 1.90366),
    (-66.419, 0.386, None),
    (143.44, 8.354, 1.834),  # 15
    (4952.704, 88.748, None),
    (216.73, 1.8, 1.60342),
    (38.511, 3.315, None),
    (50.863, 8.215, 1.437),
    (-71.433, 0.3, None),  # 20
    (52.185, 7.106, 1.437),
    (-254.535, 6.549, None),
    (83.868, 2.229, 1.8061),
    (32.475, 5.924, None),
    (51.515, 13.472, 1.437),  # 25
    (-34.405, 0.821, None),
    (-44.313, 2.4, 1.8061),
    (-126.151, 0.457, None),
    (51.144, 13.192, 1.437),
    (-41.124, 1.018, None),  # 30
    (-47.58, 2.463, 1.62004),
    (32.48, 10.724, None),
    (208.808, 8.688, 1.8086),
    (-43.01, 3.0, None),
    (101.251, 6.24, 1.85478),  # 35
    (-463.622, 3.0, None),
    (55.234, 5.912, 1.80518),
    (138.546, 7.721, None),
    (0.0, 21.016, None),
    (-33.329, 4.636, 1.5168),  # 40
    (-25.612, 2.512, None),
    (-24.532, 2.0, 1.8061),
    (204.292, 8.796, None),
    (-42.719, 7.13, 1.91082),
    (-28.775, 11.631, None),  # 45
    (-4887.657, 10.348, 1.58913),
    (-43.443, 53.755, None),
    (0.0, 13.131, None),
    (-3424.192, 5.46, 1.437),
    (-44.09, 10.337, None),  # 50
    (-30.823, 1.8, 1.8061),
    (89.752, 1.492, None),
    (53.171, 9.361, 1.437),
    (-37.488, 0.3, None),
    (106.711, 6.776, 1.59282),  # 55
    (-64.78, 11.881, None),
    (-28.07, 2.2, 1.8061),
    (211.052, 3.078, None),
    (1371.941, 13.642, 1.55032),
    (-34.666, 1.216, None),  # 60
    (-3409.579, 8.075, 1.80518),
    (-71.309, 16.128, None),
    (0.0, 85.0, 1.5168),
    (0.0, 4.0, None),
    (0.0, 3.0, 1.48749),  # 65
    (0.0, 1.5, None),  # 66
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
