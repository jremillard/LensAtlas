"""Zoom lens, 10 elements, 6.35 to 17.95 mm, f/3.6 to 3.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d11, d16, d21, d23
    1: (1.0, 10.01, 4.53, 6.48, -0.028615),
    2: (8.55, 2.45, 2.37, 8.63, -0.029511),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    5: (-0.0295123, 0.0002677629, -0.00010690933, 6.204776e-06, 6.6378182e-07, -1.8924453e-08, -2.2807156e-09, -1.0642299e-09, -1.3582263e-10),
    6: (0.0007739, 0.0002834135, -2.0219496e-05, -1.3818341e-07, 2.0669726e-06, -5.3975569e-08, 1.6890434e-08, -2.8092697e-09, 2.1808485e-10),
    13: (-0.4000683, 0.0, -0.00020141608, 0.0, 1.4908244e-06, 0.0, 5.5903571e-07, 0.0, -6.1280469e-09),
    14: (0.0062477, 0.0, 0.0002093073, 0.0, 6.3658202e-06, 0.0, 2.4545834e-07, 0.0, 1.0759209e-08),
    20: (0.0686721, 0.0, -0.0005055847, 0.0, -1.2829337e-05, 0.0, 2.4311622e-08, 0.0, 9.2006557e-09),
    21: (-0.4408171, 0.0, 0.00026374215, 0.0, -4.1889959e-06, 0.0, 6.9622172e-07, 0.0, -1.8357838e-08),
}  # fmt: skip


def rows(d6, d11, d16, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (46.9285, 0.82, 1.92286),  # 1
        (15.0, 2.2, None),
        (0.0, 10.3, 1.83481),
        (0.0, 0.1, None),
        (15.0413, 3.26, 1.6935),  # 5
        (-22.7747, d6, None),
        (-22.7142, 0.6, 1.755),
        (7.5266, 1.29, None),
        (-18.1072, 0.61, 1.51742),
        (6.9346, 1.83, 1.84666),  # 10
        (33.3034, d11, None),
        (0.0, 0.5, None),
        (6.4465, 1.93, 1.50842),
        (-30.4906, 0.3, None),
        (13.9329, 0.6, 1.84666),  # 15
        (8.5245, d16, None),
        (6.9674, 0.65, 1.92286),
        (5.0, 2.79, 1.48749),
        (-20.8484, 2.61, None),
        (-15.4088, 1.1, 1.56865),  # 20
        (-11944.28, d21, None),
        (0.0, 1.0, 1.5168),
        (0.0, d23, None),  # 23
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
