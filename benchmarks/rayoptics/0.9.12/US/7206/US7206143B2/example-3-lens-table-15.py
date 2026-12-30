"""Miniature camera lens, 4 elements, 4.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.4451, -0.010037, 0.0074001, -0.0073135, 0.0),
    3: (0.0, -0.0042131, 0.0034938, 0.0013127, 0.0),
    4: (28.7894, -0.0069309, 0.018015, -0.00075585, 0.0),
    6: (-61.1869, 0.030584, -0.0090943, 0.0013737, 0.0),
    7: (-4.7251, -0.0060839, 0.00044494, 0.0015774, 0.0),
    8: (-2.7375, -0.017588, -0.0014478, 0.00074705, -4.888e-05),
    9: (-2.7344, -0.016642, 0.00042423, 7.9273e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (3.419, 0.8507, 1.52542),
    (-6.3823, 0.321, None),
    (-9.4028, 0.6, 1.58423),
    (5.4033, 0.4938, None),  # 5
    (-4.6192, 0.9402, 1.52542),
    (-2.3567, 0.2, None),
    (1.7397, 0.9358, 1.52542),
    (1.4412, 1.5, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.3085, None),  # 11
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
