"""Miniature camera lens, 5 elements, 7.19 mm, f/2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.3307, 0.0037194, 0.0090984, -0.015246, 0.022521, -0.021619, 0.013679, -0.0054712, 0.001265, -0.00013064),
    2: (-52.1627, -0.023425, 0.25578, -0.634, 0.8206, -0.64205, 0.31721, -0.097532, 0.017132, -0.0013185),
    3: (-48.5888, -0.024665, 0.29247, -0.78391, 1.0842, -0.894, 0.46014, -0.14555, 0.025959, -0.0019947),
    4: (-48.3575, 0.12252, -0.13913, 0.43799, -1.4254, 2.8749, -3.4342, 2.4228, -0.93833, 0.15476),
    6: (99.0, -0.053579, 0.00075157, -0.18154, 0.25464, -0.21792, 0.097129, -0.015753, 0.0, 0.0),
    7: (33.8206, -0.058545, -0.020826, -0.053441, 0.076002, -0.038984, 0.0010369, 0.0045318, 0.0, 0.0),
    8: (-54.7704, -0.064303, 0.11747, -0.041306, -0.0058346, 0.0060975, -0.0011967, 7.5596e-05, 0.0, 0.0),
    9: (52.2955, 0.048062, 0.053285, 0.018623, -0.05179, 0.028952, -0.0076647, 0.00077675, 0.0, 0.0),
    10: (-9.7327, -0.20485, 0.097262, -0.058755, 0.024421, -0.0048151, 0.00040768, -1.0561e-05, 0.0, 0.0),
    11: (80.6212, -0.19494, 0.099115, -0.057283, 0.021529, -0.0041722, 0.00017479, 3.0156e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.868, 1.2693, 1.55),  # 1
    (-4.529, 0.0541, None),
    (-4.0217, 0.3139, 1.65),
    (4.3609, 0.33, None),
    (0.0, 0.2938, None),  # 5
    (11.7405, 0.3283, 1.68),
    (-11.1382, 0.3118, None),
    (-4.8033, 0.26, 1.55),
    (10.1139, 1.6646, None),
    (-4.8993, 0.2745, 1.55),  # 10
    (-14.697, 0.4835, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.606, None),  # 13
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
