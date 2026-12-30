"""Projection television lens with a thin correction lens, 6 lenses, f = 135.71 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d13
    1: (48.71, 11.73),
    2: (44.8, 5.42),
    3: (41.5, 1.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.911e-07, -7.792e-11, 7.366e-15, -4.384e-18, 7.916e-22, -3.5e-26),
    2: (0.0, -1.945e-07, -5.934e-11, 7.111e-15, -3.414e-18, 7.097e-22, -4.415e-26),
    9: (0.0, -3.015e-08, 8.356e-11, -1.079e-13, 4.778e-17, -1.167e-20, -8.726e-26),
    10: (0.0, 2.618e-08, -3.268e-11, 9.906e-14, -1.459e-16, 7.475e-20, -1.894e-23),
    11: (0.0, 1.161e-06, -6.628e-10, 4.292e-13, 9.961e-18, -5.969e-20, 1.511e-23),
    12: (0.0, 7.359e-07, -5.86e-10, 2.597e-13, -4.923e-17, 1.168e-24, 6.336e-25),
}  # fmt: skip


def rows(d2, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (184.313, 17.3, 1.491),  # 1
        (-4893.612, d2, None),
        (-255.343, 5.89, 1.689),
        (123.551, 1.03, None),
        (131.041, 28.64, 1.589),  # 5
        (-177.989, 0.2, None),
        (109.648, 30.28, 1.517),
        (-205.352, 6.26, None),
        (78.134, 10.0, 1.491),
        (67.389, 60.21, None),  # 10
        (-48.859, 4.0, 1.491),
        (-252.989, 1.302, None),
        (0.0, d13, None),  # 13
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
