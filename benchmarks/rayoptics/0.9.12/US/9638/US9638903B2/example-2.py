"""Zoom projection lens, 14 elements, 13 to 19.6 mm, f/2.55 to 3.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.65  # no value depends on it

POSITIONS = {  # d6, d13, d15, d20, d27
    1: (6.15, 9.79, 8.9, 1.43, 32.63655),
    2: (9.34, 3.34, 5.38, 2.22, 38.54436),
    3: (9.63, 0.8, 0.8, 3.02, 44.437018),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 7.5167e-05, -1.3938e-07, 1.9731e-10, -2.1512e-14, -3.1062e-16, 5.5741e-19, -3.7441e-22),
    4: (0.0, 7.236e-05, -7.1757e-08, -1.0107e-10, 5.0654e-13, 6.3442e-16, -3.0366e-18, 1.9049e-21),
    26: (0.0, -1.1005e-05, 8.1058e-08, -2.5836e-10, 5.844e-12, 0.0, 0.0, 0.0),
    27: (0.0, 1.9459e-05, 8.9295e-08, -7.0144e-10, 9.6074e-12, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d20, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (42.925, 2.3, 1.834),  # 1
        (27.025, 6.68, None),
        (-50.899, 4.0, 1.53159),
        (-100.04, 4.62, None),
        (122.391, 2.0, 1.84666),  # 5
        (30.005, d6, None),
        (77.762, 5.81, 1.7847),
        (-54.705, 0.3, None),
        (-155.918, 1.6, 1.497),
        (18.674, 6.59, None),  # 10
        (-48.419, 5.93, 1.64769),
        (-17.96, 3.73, 1.7725),
        (-102.424, d13, None),
        (81.589, 3.49, 1.697),
        (-486.914, d15, None),  # 15
        (32.258, 3.78, 1.6935),
        (200.172, 11.56, None),
        (20.135, 4.13, 1.497),
        (-110.425, 0.3, None),
        (0.0, d20, None),  # 20
        (-117.692, 1.6, 1.834),
        (12.966, 4.53, 1.48749),
        (-65.449, 2.42, None),
        (-16.005, 1.55, 1.8061),
        (-29.327, 0.25, None),  # 25
        (62.689, 4.94, 1.48749),
        (-17.74, d27, None),  # 27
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
