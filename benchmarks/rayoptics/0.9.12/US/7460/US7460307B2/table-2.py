"""Projection lens, 9 elements, 8.81 mm, f/2.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.44  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (27.7686, 5.38419e-06, -1.59833e-08, 1.68962e-11, -9.99602e-15),
    4: (-1.3507, 1.10062e-05, -3.01253e-08, -2.07365e-11, 3.67751e-14),
    11: (-0.7178, -0.000110172, 5.28612e-07, -3.62993e-09, 2.15369e-11),
    12: (-8.966, -5.69466e-05, 5.17429e-07, -1.37044e-09, 7.02016e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (49.66, 3.0, 1.58913),  # 1
    (25.254, 12.98, None),
    (168.753, 6.0, 1.525),
    (17.253, 69.57, None),
    (25.952, 2.48, 1.72825),  # 5
    (267.42, 1.7, None),
    (0.0, 12.18, None),
    (-30.732, 1.0, 1.8045),
    (38.888, 5.35, 1.497),
    (-21.306, 1.2, None),  # 10
    (-27.254, 3.0, 1.525),
    (-38.151, 0.2, None),
    (-49.483, 1.2, 1.80518),
    (48.962, 6.25, 1.497),
    (-24.213, 0.2, None),  # 15
    (68.036, 7.4, 1.48749),
    (-22.452, 0.9, None),
    (0.0, 30.0, 1.51633),
    (0.0, 9.50095, None),  # 19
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
out["f"] = focal_length(lens)
print(json.dumps(out))
