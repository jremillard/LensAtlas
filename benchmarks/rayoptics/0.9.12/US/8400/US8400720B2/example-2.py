"""Projection zoom lens, 15 elements, 34 to 57.98 mm, f/1.97 to 2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d11, d14, d17, d25, d31
    1: (33.92, 25.88, 5.9, 1.5, 1.02, 7.047237),
    2: (13.86, 18.76, 9.51, 6.98, 19.25, 6.757644),
    3: (3.62, 5.6, 9.85, 18.49, 30.59, 6.380818),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -4.535e-06, 4.84e-09, -4.557e-13, -4.466e-14, 1.632e-17),
    4: (0.0, -1.084e-05, -1.282e-09, 1.422e-12, -8.458e-14, 5.324e-17),
}  # fmt: skip


def rows(d9, d11, d14, d17, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (32.54, 6.39, 1.8118),  # 1
        (22.05, 9.4, None),
        (116.41, 2.5, 1.5852),
        (37.13, 8.51, None),
        (-38.69, 1.8, 1.489),  # 5
        (313.77, 3.21, 1.8118),
        (-117.02, 2.85, None),
        (-177.81, 2.95, 1.732),
        (-69.71, d9, None),
        (57.53, 4.29, 1.732),  # 10
        (463.14, d11, None),
        (57.09, 2.96, 1.8118),
        (204.17, 5.0, None),
        (0.0, d14, None),
        (-256.48, 1.5, 1.7038),  # 15
        (28.62, 5.44, 1.5181),
        (-101.39, d17, None),
        (36.89, 4.21, 1.5181),
        (-62.85, 2.3, 1.6771),
        (30.19, 6.54, None),  # 20
        (-20.77, 1.35, 1.7249),
        (90.07, 8.56, 1.489),
        (-27.08, 1.0, None),
        (144.18, 7.99, 1.4983),
        (-38.45, d25, None),  # 25
        (82.04, 4.55, 1.8155),
        (-306.37, 1.51, None),
        (0.0, 31.74, 1.5181),
        (0.0, 7.5, 1.5181),
        (0.0, 19.5, 1.8119),  # 30
        (0.0, d31, None),  # 31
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
