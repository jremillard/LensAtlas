"""Projection lens, 14 elements, 9.69 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.48  # no value depends on it

POSITIONS = {  # d6, d9, d27
    1: (19.84, 27.87, 0.01191499),
    2: (18.22, 29.49, 0.008857666),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-1.2, 0.00015982805, 1.926191e-05, -6.0579522e-07, 3.2229307e-09, 1.1245388e-10, -3.8068485e-13, -1.9421366e-14, -1.5528181e-16, -1.566169e-19, 8.3666924e-20, 0.0, 0.0, 0.0, 0.0),
    2: (-4.7978309, 0.00020256023, 9.86627e-06, -1.0879106e-07, -4.782424e-09, -6.1037785e-11, 4.4385357e-13, 3.8630603e-14, 6.1553576e-16, 8.2436488e-18, -4.6605856e-19, 0.0, 0.0, 0.0, 0.0),
    19: (-1.0, 0.0, 2.3294883e-05, -4.4428306e-06, 1.3581295e-07, 4.2445477e-08, -3.0676933e-09, -3.1339415e-11, 5.9757058e-12, 3.8872992e-17, 1.1167434e-15, 1.4272859e-16, 1.3132091e-17, -6.7638973e-19, -1.0360846e-19),
    20: (-1.0, 0.0, 3.1617149e-05, -4.6207882e-06, 2.919822e-07, 4.634069e-09, 7.7808553e-10, -2.2553849e-10, 1.0192641e-11, 7.8368581e-16, 2.6020992e-16, 1.3459554e-17, -4.9950367e-18, 1.8731157e-18, -1.6189195e-19),
}  # fmt: skip


def rows(d6, d9, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (-71.427, 7.0, 1.491),  # 1
        (-437.949, 9.71, None),
        (40.765, 2.2, 1.5168),
        (25.116, 7.55, None),
        (124.983, 1.8, 1.84666),  # 5
        (18.705, d6, None),
        (-23.683, 1.5, 1.64),
        (301.481, 5.0, 1.64769),
        (-31.075, d9, None),
        (46.271, 2.95, 1.84666),  # 10
        (-560.415, -1.0, None),
        (0.0, 12.47, None),
        (26.404, 1.2, 1.83481),
        (17.241, 8.43, 1.48749),
        (-29.91, 0.1, None),  # 15
        (-28.573, 1.95, 1.83481),
        (25.465, 7.76, 1.5168),
        (-31.723, 2.27, None),
        (3481.75, 3.2, 1.51007),
        (-199.986, 2.4, None),  # 20
        (-140.435, 1.5, 1.84666),
        (33.847, 6.39, 1.497),
        (-63.863, 0.4, None),
        (51.608, 8.48, 1.497),
        (-34.802, 12.2, None),  # 25
        (0.0, 26.3, 1.51633),
        (0.0, d27, None),  # 27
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
print(json.dumps(out))
