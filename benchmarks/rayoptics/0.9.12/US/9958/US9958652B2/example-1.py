"""Projection lens, 19 elements, 8.526 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 0.43  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 3.5486e-05, -6.0617e-08, 1.3329e-10, -2.2141e-13, 1.7953e-16, -2.2947e-20, -1.6731e-22),
    4: (-0.97988, -8.0222e-06, 2.8739e-07, -1.2886e-09, 4.1206e-12, -2.3948e-14, 6.5846e-17, -6.0175e-20),
    19: (0.0, 4.7865e-05, 4.2783e-08, -1.2621e-09, -4.5693e-12, 9.3387e-14, -3.9802e-16, 5.8023e-19),
    20: (0.0, 7.2795e-05, -3.6637e-07, 1.4148e-09, -1.2826e-11, 9.0306e-14, -3.0403e-16, 3.9255e-19),
    34: (0.0, -2.1241e-05, -2.951e-08, 1.4739e-10, -3.6384e-13, 1.2335e-15, 1.9887e-18, -7.2994e-21),
    35: (0.0, -8.9198e-06, -1.4234e-08, 1.8868e-11, 5.6434e-13, -3.1217e-15, 9.9719e-18, -1.067e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (64.06, 3.5, 1.812),  # 1
    (29.873, 4.08, None),
    (50.099, 3.2, 1.585),
    (11.754, 29.15, None),
    (171.502, 2.5, 1.854),  # 5
    (18.717, 6.5, 1.597),
    (-15.196, 0.71, None),
    (-12.58, 1.2, 1.854),
    (71.081, 7.4, 1.597),
    (-18.79, 0.5, None),  # 10
    (88.475, 9.9, 1.44),
    (-27.447, 11.08, None),
    (79.526, 6.0, 1.933),
    (-302.586, 5.72, None),
    (24.245, 6.5, 1.816),  # 15
    (39.811, 19.0, None),
    (-26.429, 1.5, 1.518),
    (96.107, 9.23, None),
    (-165.929, 3.0, 1.533),
    (47.946, 8.82, None),  # 20
    (-114.334, 8.0, 1.854),
    (-27.741, 6.44, None),
    (27.428, 6.6, 1.776),
    (149.004, 16.41, None),
    (0.0, 8.17, None),  # 25
    (-22.711, 2.0, 1.812),
    (148.918, 4.2, 1.591),
    (-21.08, 1.99, None),
    (-14.972, 1.5, 1.725),
    (24.868, 8.0, 1.597),  # 30
    (-28.885, 0.5, None),
    (58.989, 9.5, 1.597),
    (-33.059, 1.0, None),
    (-91.762, 6.2, 1.585),
    (-32.811, 2.0, None),  # 35
    (0.0, 35.0, 1.518),
    (0.0, 2.0, None),
    (0.0, 17.7, 1.812),
    (0.0, 2.61, None),  # 39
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
