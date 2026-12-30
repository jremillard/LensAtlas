"""Zoom lens, 15 elements, 22.5 to 215 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d28, d30
    1: (0.899, 21.445, 4.398, 5.0, 29.046348),
    2: (22.118, 10.154, 1.437, 16.012, 50.039169),
    3: (50.328, 0.7, 0.198, 10.219, 60.027014),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    6: (0.0, 6.863e-06, -3.55e-08, 7.3388e-10, -8.4946e-12, 6.4156e-14, -2.4657e-16, 3.7584e-19),
    25: (0.0, -8.3708e-06, 1.4399e-09, -8.8323e-09, -7.2662e-12, 8.0843e-13, 2.1851e-14, -2.7542e-16),
    26: (0.0, 6.7745e-05, 2.8307e-07, -1.0127e-08, -4.1213e-11, 2.1062e-12, 1.631e-14, -3.3318e-16),
}  # fmt: skip


def rows(d5, d13, d20, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (110.602, 1.8, 1.834),  # 1
        (53.2, 6.7, 1.4931),
        (-377.293, 0.1, None),
        (47.435, 5.4, 1.4931),
        (289.611, d5, None),  # 5
        (83.877, 1.0, 1.6172),
        (14.998, 6.93, None),
        (-35.169, 1.0, 1.7545),
        (43.882, 0.1, None),
        (27.783, 3.44, 1.75),  # 10
        (-32.7, 0.94, None),
        (-20.723, 1.0, 1.7545),
        (241.171, d13, None),
        (0.0, 0.1, None),
        (21.489, 2.927, 1.48749),  # 15
        (-64.867, 0.1, None),
        (21.54, 3.527, 1.48749),
        (-66.531, 1.546, None),
        (-28.061, 1.0, 1.80741),
        (62.424, d20, None),  # 20
        (22.465, 3.93, 1.50378),
        (-30.496, 0.1, None),
        (-50.942, 2.04, 1.7985),
        (-30.153, 1.5, None),
        (-48.453, 1.0, 1.77551),  # 25
        (38.014, 0.1, None),
        (14.831, 1.0, 1.48749),
        (13.819, d28, None),
        (26.798, 1.65, 1.7545),
        (34.248, d30, None),  # 30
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
