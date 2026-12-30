"""Folded telephoto lens for phones, 14.1 mm F/2.45, example 1000. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 555.0  # nm
STOP = 1
EPD = 0.71  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -0.00013, -1.2e-05, -1.85e-06, 1.87e-07, -5.47e-08, 3.88e-09, -2.08e-10),
    3: (0.0, 0.000773, -0.000267, -5.52e-06, 2.38e-06, -1.56e-07, 8.6e-09, -2.61e-10),
    4: (0.0, -0.000746, -0.000436, -1.63e-05, 5.83e-06, 2.11e-08, -4.48e-08, 1.98e-09),
    5: (0.0, -0.0019, 2.66e-05, -1.3e-06, 1.6e-06, -9.67e-07, 9.65e-08, -2.76e-09),
    6: (0.0, 0.00167, -0.00058, 8.83e-05, -5.04e-06, 5.46e-07, -1.04e-07, 4.93e-09),
    7: (0.0, 0.00306, -0.000299, -5.92e-05, 3.02e-05, -3.15e-06, 3.96e-07, -2.26e-08),
    8: (0.0, -0.0019, 0.000391, -0.000126, 5.48e-06, 1.13e-06, -1.54e-07, 5.51e-09),
    9: (0.0, -0.00156, 0.000281, -1.86e-05, -6.04e-06, 1.08e-06, -7.98e-08, 2.33e-09),
    10: (0.0, -0.00381, -0.000127, 0.000113, -1.19e-05, 2.81e-07, 1.09e-07, -6.13e-09),
    11: (0.0, -0.00387, -0.000718, 0.000183, -3.44e-05, 4.58e-06, -4.02e-07, 1.43e-08),
    12: (0.0, -0.0257, 0.00122, -4.89e-05, -4.84e-06, -2.96e-06, 6.02e-07, -2.54e-08),
    13: (0.0, -0.0237, 0.00234, -0.000149, -1.79e-06, 1.11e-06, -5e-08, 4.36e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.121, None),  # 1
    (4.321, 2.708, 1.48),
    (208.561, 0.539, None),
    (23.819, 0.709, 1.57),
    (-11.728, 0.062, None),  # 5
    (-8.405, 0.308, 1.61),
    (7.678, 0.811, None),
    (-58.073, 1.934, 1.67),
    (-5.062, 0.038, None),
    (-35.454, 1.794, 1.61),  # 10
    (9.54, 1.157, None),
    (-67.401, 0.525, 1.67),
    (12.096, 3.371, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.35, None),  # 15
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
