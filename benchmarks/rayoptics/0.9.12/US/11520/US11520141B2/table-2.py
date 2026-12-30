"""Miniature camera lens, 7 elements, 3.3 mm, f/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.76, -0.00204, -0.000411, -2.76e-05, 8.99e-07, 2.82e-07, -1.41e-08),
    4: (-1.35, 0.00256, -0.000457, -0.000204, 3.2e-05, -1.47e-06, -8.76e-09),
    5: (-3.71, -0.0102, -2.89e-05, 4.9e-05, -1.14e-05, 3.28e-06, -3.75e-07),
    6: (-1.14, 0.000971, -0.000203, -1.11e-05, 6.9e-06, -6.26e-07, 9.23e-09),
    7: (5.56, 0.00122, -8.5e-05, 1.12e-05, -6.22e-07, -5.9e-09, 4.7e-10),
    8: (-7.04, 0.00105, -6.23e-05, 7.71e-06, -2.22e-07, -1.57e-08, 4.81e-10),
    9: (4.2, 0.00337, -0.000215, 1.27e-06, 1.09e-06, -9.47e-08, 2.99e-09),
    10: (-5.95, -0.000839, 0.000123, 1.28e-05, -9.06e-07, -9.55e-08, 6.61e-09),
    11: (-5.0, -0.00223, 0.000124, 1.84e-05, -1.19e-06, -1.29e-07, 6.58e-09),
    12: (-2.28, 0.00232, -0.00063, 0.000101, 3.18e-06, -5.02e-07, -1.86e-08),
    13: (-39.79, -0.00695, 0.0008, 5.9e-06, -5.19e-06, 3.33e-08, 1.9e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.99, 0.8, 1.59),  # 1
    (4.28, 0.8, None),
    (2.57, 1.2, 1.54),
    (1.99, 3.2, None),
    (-3.2, 1.2, 1.64),  # 5
    (-5.11, 0.5, None),
    (19.02, 2.5, 1.81),
    (-7.07, 0.5, None),
    (9.63, 2.5, 1.54),
    (-10.61, 0.2, None),  # 10
    (-46.28, 1.0, 1.66),
    (3.5, 3.0, 1.54),
    (-6.43, 3.28485, None),  # 13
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
