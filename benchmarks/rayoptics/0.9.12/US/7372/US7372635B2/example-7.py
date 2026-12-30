"""Zoom lens, 10 elements, 6.843 to 19.573 mm, f/3.57 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.34  # no value depends on it

POSITIONS = {  # d6, d11, d12, d17, d19, d21
    1: (0.5, 6.55, 7.56, 2.02, 1.92, 2.21),
    2: (3.73, 3.28, 4.67, 4.98, 2.33, 1.77),
    3: (6.08, 1.0, 0.7, 8.88, 2.39, 1.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000193192, 4.10684e-06, 1.77491e-10, -1.05706e-08),
    6: (0.0, -0.00014217, 4.60665e-06, 7.02385e-10, -1.05899e-08),
    13: (0.0, -1.95103e-07, 2.19405e-05, 2.23919e-07, -8.90974e-09),
    14: (0.0, 0.000185441, 3.01532e-05, 1.73945e-10, -5.9766e-11),
    20: (0.0, 0.000816616, -4.47035e-05, 2.00898e-06, -1.52665e-08),
    21: (0.0, 0.00152688, -6.57459e-05, 2.10197e-06, 1.60992e-12),
}  # fmt: skip


def rows(d6, d11, d12, d17, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (122.393, 0.8, 1.92286),  # 1
        (9.887, 1.5, None),
        (0.0, 7.2, 1.68714),
        (0.0, 0.15, None),
        (16.86, 2.3, 1.77377),  # 5
        (-16.768, d6, None),
        (0.0, 0.8, 1.883),
        (22.13, 0.7, None),
        (-15.823, 0.8, 1.883),
        (9.15, 2.0, 1.8081),  # 10
        (-42.96, d11, None),
        (0.0, d12, None),
        (9.862, 2.2, 1.7433),
        (-34.207, 0.2, None),
        (6.561, 4.01, 1.51742),  # 15
        (-124.699, 0.8, 1.92286),
        (4.4, d17, None),
        (55.334, 0.8, 1.84666),
        (23.823, d19, None),
        (10.738, 2.8, 1.497),  # 20
        (-11.748, d21, None),
        (0.0, 0.88, 1.54771),
        (0.0, 0.89, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.6, None),  # 25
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
