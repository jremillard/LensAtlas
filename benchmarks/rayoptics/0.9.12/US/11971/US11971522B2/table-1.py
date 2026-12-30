"""Miniature camera lens, 6 elements, 6.18 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.471, -0.0017205, -0.047566, 0.13985, -0.24609, 0.25964, -0.16735, 0.064381, -0.013581, 0.0012117),
    2: (-99.0, -0.0083283, 0.02374, -0.021831, -0.059105, 0.16434, -0.17199, 0.092404, -0.025305, 0.0028034),
    3: (-19.6446, -0.093808, 0.26467, -0.76005, 1.2383, -1.1873, 0.66286, -0.1994, 0.025195, -0.00010682),
    4: (-3.987, -0.08153, 0.61018, -2.0904, 4.1122, -5.0163, 3.8478, -1.8087, 0.47816, -0.054739),
    5: (-2.3129, -0.042601, 0.27733, -0.86266, 1.5412, -1.7007, 1.1721, -0.48838, 0.11206, -0.01084),
    6: (-52.4168, 0.0057773, -0.030013, -0.055318, 0.18122, -0.27366, 0.2547, -0.14556, 0.045663, -0.0059208),
    7: (5.8436, 0.12398, 0.11246, -1.5924, 3.9443, -6.5142, 7.0526, -4.6611, 1.7046, -0.26369),
    8: (-15.9801, 0.28608, -0.18114, -0.86469, 1.8411, -2.4494, 2.5994, -1.8308, 0.7065, -0.11222),
    9: (14.2325, 0.43829, -1.3119, 2.9195, -5.3486, 6.4876, -4.7833, 2.0421, -0.46019, 0.041877),
    10: (99.0, -0.28454, 0.31519, -0.1276, -0.40243, 0.73189, -0.56606, 0.23574, -0.052097, 0.0048616),
    11: (-4.7275, -0.28504, 0.39817, 0.098816, -0.786, 0.92454, -0.54274, 0.17718, -0.030785, 0.0022273),
    12: (-99.0, -0.16187, 0.27572, -0.21379, 0.072464, 0.0005743, -0.0075409, 0.0021435, -0.00024594, 1.0195e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.1062, 0.7235, 1.53),  # 1
    (-1171.8634, 0.2133, None),
    (2.6841, 0.2, 1.61),
    (1.2682, 0.1316, None),
    (2.1755, 0.7697, 1.53),  # 5
    (4.8852, 1.3133, None),
    (-3.157, 0.2269, 1.53),
    (-1.4944, 0.05, None),
    (-5.0756, 0.4103, 1.61),
    (226.0494, 0.1582, None),  # 10
    (-2.5295, 0.2, 1.53),
    (-15.8143, 0.4727, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.9206, None),  # 14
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
