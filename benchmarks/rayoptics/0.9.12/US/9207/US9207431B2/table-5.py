"""Miniature camera lens, 6 elements, 7.04 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.01632, -0.00185, -3.72e-05, -0.000525, 0.000143, -4.2e-05, 7.06e-07),
    2: (-57.1935, 0.00391, -0.00223, -0.000505, 8.17e-05, 1.06e-05, -5.64e-06),
    3: (2.28203, -0.00925, 0.00353, -0.00171, 0.000234, -7.32e-07, 0.0),
    4: (-0.49077, -0.0211, 0.00646, 0.00147, -0.00167, 0.000376, 0.0),
    5: (-1.0, -0.0135, 0.00103, -0.00145, 0.000838, -0.000321, 5.21e-05),
    6: (-1.0, -0.00784, 0.002, -0.00157, 0.000459, -8.34e-05, 5.31e-06),
    10: (-3.56857, -0.0192, 0.00349, -0.000577, 6.55e-05, -2.13e-06, -8.28e-08),
    11: (-1.0, -0.00757, 0.000593, 5.32e-06, -2.43e-06, 1.13e-07, -1.82e-09),
    12: (-6.47103, -0.00872, 0.00096, -9.72e-05, 5.67e-06, -1.53e-07, 1.43e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.666, 1.1, 1.544),  # 1
    (-10.298, 0.03, None),
    (4.515, 0.68, 1.643),
    (2.297, 0.7, None),
    (-11.064, 0.8, 1.531),  # 5
    (-4.64, 0.03, None),
    (-4.646, 0.5, 1.643),
    (-7.744, 0.74, None),
    (-4.033, 1.48, 1.544),
    (-1.568, 0.03, None),  # 10
    (11.637, 1.19, 1.531),
    (1.719, 1.0, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.9, None),  # 14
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
