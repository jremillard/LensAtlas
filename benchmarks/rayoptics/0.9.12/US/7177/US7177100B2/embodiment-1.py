"""Zoom lens, 7 elements, 6.4 to 18.29 mm, f/2.9 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d12, d16
    1: (20.72, 9.19, 2.214405),
    2: (11.51, 13.21, 2.209211),
    3: (3.2, 23.55, 2.220066),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (-0.981143, 0.00014628156, 1.1725652e-06, -2.7510086e-06, 2.0584142e-08, 6.1709821e-08, 6.9912408e-10, -7.6308044e-11, -2.7846759e-12, 3.0334734e-14, -5.7004328e-15, 1.1884068e-14, 6.836628e-16),
    4: (-0.656705, -1.1290997e-05, 1.4159479e-05, -3.0730927e-05, 1.502302e-06, 2.1704052e-08, -1.5480137e-09, -1.2388226e-09, -2.8084509e-11, -2.1235912e-12, -4.9691181e-14, -7.2728043e-14, -1.1028746e-15),
    11: (-0.796409, 0.00017251536, -0.00053607945, 6.9405163e-05, 7.827676e-06, 7.9178787e-06, 4.054915e-08, -1.5915411e-07, -4.0031367e-09, 0.0, 0.0, 0.0, 0.0),
    12: (0.219653, 0.00026545502, 0.00042031185, -2.4978599e-05, 3.5870891e-05, 9.5800549e-06, 1.2334451e-09, -2.3555291e-07, -7.2762668e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (29.8007, 1.2, 1.83481),  # 1
        (9.4007, 1.58, None),
        (11.9779, 1.4, 1.80348),
        (6.7161, 3.45, None),
        (12.3819, 2.8, 1.92286),  # 5
        (20.6923, d6, None),
        (0.0, 0.5, None),
        (8.3428, 5.09, 1.804),
        (-21.6059, 0.67, 1.92286),
        (21.6059, 0.88, None),  # 10
        (-20.1687, 1.8, 1.5176),
        (-13.1162, d12, None),
        (19.2776, 2.22, 1.48749),
        (0.0, 1.5, None),
        (0.0, 1.11, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
