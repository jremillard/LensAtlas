"""Folded telephoto lens for phones, 17.37 mm F/2.35, example 800. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 555.0  # nm
STOP = 1
EPD = 0.88  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -2.45e-06, 1.03e-05, -9.26e-07, 8.22e-08, -2.68e-09, 5.28e-13, -2.97e-14),
    3: (0.0, -7.38e-05, 1.77e-06, -1.09e-06, 1.02e-07, -1.97e-09, -7.4e-14, 9.91e-15),
    4: (0.0, -0.00119, -1.87e-05, 1.97e-06, 1.94e-07, -7.91e-09, 3.55e-12, 4.1e-13),
    5: (0.0, -0.000278, -0.000226, -8.07e-06, 2.41e-06, -8.91e-08, 1.09e-09, 8.66e-13),
    6: (0.0, 0.00131, -0.000527, 7.78e-06, -2.89e-06, 5.28e-07, -1.95e-08, -4.33e-13),
    7: (0.0, 0.000597, -0.000277, -1.68e-05, 5.15e-06, -2.86e-07, 7.01e-09, 6.35e-12),
    8: (0.0, -0.0022, 0.000174, -3.81e-05, 1.19e-06, 1.26e-07, -6.82e-09, -5.07e-12),
    9: (0.0, -0.00195, -0.000173, -6.31e-06, 3.1e-07, 2.95e-07, -3.4e-08, 1.09e-09),
    10: (0.0, 0.000116, -0.000854, 3.38e-05, 8.06e-06, -1.52e-07, -2.21e-08, 1.29e-10),
    11: (0.0, 0.000428, -0.000722, 4.63e-05, 3.53e-06, 2.9e-08, -2.34e-08, 6.33e-10),
    12: (0.0, -0.00311, -0.000103, -6.08e-06, 3.71e-07, 2.55e-08, -6.72e-08, 5.93e-09),
    13: (0.0, -0.00309, 0.000109, 8.66e-06, -2.01e-06, -1.59e-07, 3.54e-08, -1.12e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.543, None),  # 1
    (5.876, 3.001, 1.48),
    (-30.47, 0.373, None),
    (-34.332, 2.433, 1.61),
    (11.925, 0.892, None),  # 5
    (-30.326, 2.043, 1.67),
    (-7.77, 0.035, None),
    (-22.896, 1.591, 1.54),
    (-8.758, 0.224, None),
    (-69.824, 1.017, 1.61),  # 10
    (2962.171, 0.927, None),
    (-4.642, 0.347, 1.61),
    (-38.037, 5.279, None),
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
