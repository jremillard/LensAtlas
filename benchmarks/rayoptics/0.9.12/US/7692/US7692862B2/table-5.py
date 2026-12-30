"""Zoom lens, 12 elements, 3.41 to 32.69 mm, f/1.85 to 1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.17  # no value depends on it

POSITIONS = {  # d5, d10, d17, d22, d24
    1: (0.7, 17.75, 5.21, 3.0, 0.99473),
    2: (10.17, 8.28, 2.97, 5.24, 0.99423),
    3: (15.96, 2.49, 3.49, 4.71, 0.99582),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    14: (-0.13227, -0.000156356, 0.000151065, -3.76654e-05, 1.56106e-06, 2.70651e-07, 1.59144e-08, 7.80958e-11, -5.18904e-11),
    16: (-0.39632, 0.0, -0.000153947, 0.0, 4.25136e-07, 0.0, -7.08693e-08, 0.0, -7.58796e-10),
    21: (-2.06167, 0.000559352, -0.00040905, 3.84915e-05, 1.137e-06, -4.67036e-07, -7.46329e-08, -4.27465e-09, 6.60857e-11),
    22: (0.41302, 0.000429467, 0.000131854, 2.07753e-05, 7.53172e-07, -3.33037e-08, -2.24279e-08, -5.29518e-09, -8.42938e-10),
}  # fmt: skip


def rows(d5, d10, d17, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (47.102, 1.15, 1.8466),  # 1
        (22.749, 5.14, 1.62041),
        (-146.766, 0.1, None),
        (20.373, 3.36, 1.71299),
        (62.968, d5, None),  # 5
        (0.0, 0.6, 1.88299),
        (6.282, 2.2, None),
        (-11.45, 0.59, 1.72915),
        (6.293, 2.48, 1.8466),
        (637.375, d10, None),  # 10
        (0.0, 1.0, None),
        (25.735, 1.55, 1.62004),
        (-47.903, 1.2, None),
        (-20.897, 1.1, 1.80348),
        (-1222.121, 0.8, None),  # 15
        (8.149, 1.26, 1.51007),
        (12.824, d17, None),
        (-150.223, 0.63, 1.8466),
        (14.503, 1.99, 1.48749),
        (-138.706, 0.1, None),  # 20
        (10.473, 3.54, 1.51537),
        (-9.024, d22, None),
        (0.0, 14.95, 1.5168),
        (0.0, d24, None),  # 24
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
