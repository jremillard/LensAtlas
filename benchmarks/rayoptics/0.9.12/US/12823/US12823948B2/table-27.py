"""Camera lens, 8 elements, 16.57 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.82  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-7.86, 0.00206, -6.5e-05, 3.88e-06, 1.3e-06, -4.13e-07, 5.62e-08, -4.05e-09, 1.52e-10, -2.31e-12),
    3: (4.94, 0.000354, -3.77e-05, 1.76e-05, -2.53e-06, -4.14e-09, 5.09e-08, -6.67e-09, 3.63e-10, -7.45e-12),
    7: (1.05, -0.000596, -0.000446, 3.8e-06, 7.66e-05, -5.21e-05, 1.63e-05, -2.87e-06, 2.7e-07, -1.08e-08),
    8: (0.625, 0.00983, -0.0041, 0.00161, -0.000568, 0.000157, -3.11e-05, 4.08e-06, -3.15e-07, 1.06e-08),
    9: (2.42, -0.000203, 0.000167, 2.64e-05, 1.46e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.66, -0.0094, 0.00262, 0.00218, -0.00294, 0.00178, -0.000625, 0.00013, -1.5e-05, 7.34e-07),
    11: (47.0, -0.0037, -1.84e-05, 0.000193, -5.14e-05, -3.64e-06, 0.0, 0.0, 0.0, 0.0),
    12: (37.2, 0.00325, 4.47e-05, -0.000137, -1.69e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-99.0, 0.00333, 0.00138, -0.000734, 4.89e-05, 1.99e-05, -4.18e-06, 3.35e-07, -1.26e-08, 1.82e-10),
    14: (-1.71, 0.00561, -0.000929, 4.15e-06, -4.51e-05, 9.05e-06, 6.62e-07, -2.54e-07, 1.93e-08, -4.71e-10),
    15: (0.0, -0.00464, -0.00122, 3.52e-06, 8.8e-06, -1.91e-07, 0.0, 0.0, 0.0, 0.0),
    16: (4.66, -0.0136, 0.000691, -3.94e-05, 9.38e-07, 6e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (8.496, 1.3, 1.5356),
    (12.406, 1.15, None),
    (0.0, 3.2, 1.931),
    (0.0, 3.2, 1.931),  # 5
    (0.0, 3.3, None),
    (4.053, 1.851, 1.536),
    (-7.029, 0.102, None),
    (-7.074, 1.094, 1.619),
    (3.703, 0.898, None),  # 10
    (-15.212, 0.4, 1.546),
    (-17.684, 0.1, None),
    (324.547, 1.199, 1.667),
    (-4.011, 0.562, None),
    (-10.923, 0.694, 1.644),  # 15
    (10.49, 4.3, None),
    (0.0, 0.11, 1.518),
    (0.0, 1.711, None),  # 18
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
