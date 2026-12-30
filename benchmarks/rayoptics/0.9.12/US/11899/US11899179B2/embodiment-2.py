"""Miniature camera lens, 6 elements, 2.88 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-96.5817, 0.00046477, -1.4732e-06, -1.2465e-07, 2.6262e-09, -2.3574e-11, 1.0263e-13, -1.7716e-16),
    2: (-3.7245, 0.0028727, -4.1367e-05, 1.0726e-05, -7.1957e-07, -3.3464e-09, 1.052e-09, -1.6584e-11),
    3: (-1.5484, -0.0034715, 0.0013273, -0.00018236, 1.5866e-05, -1.0631e-06, 4.9736e-08, -1.0246e-09),
    4: (-2.8751, 0.003464, 0.0025343, -0.0005726, -2.0901e-05, 4.4465e-05, -8.3579e-06, 5.6071e-07),
    5: (26.1832, -0.0031203, 0.0031269, -0.0048854, 0.0036211, -0.0016301, 0.0003945, -4.0152e-05),
    6: (-1.637, -0.0065522, 0.0038981, -0.0010261, 0.00016508, -5.8831e-06, -1.6502e-06, 1.422e-07),
    7: (99.0, -0.012615, 0.0046649, -0.0010699, 0.00015681, -1.3624e-05, 6.5289e-07, -1.387e-08),
    8: (-0.5593, 0.00092053, -0.0012354, 0.00014267, 1.5942e-05, -5.8686e-06, 5.1816e-07, -1.472e-08),
    9: (-12.9992, -0.0010335, -0.0016705, 0.00029537, -1.5387e-05, -1.5565e-06, 1.8989e-07, -5.2145e-09),
    10: (6.7961, -0.0048205, 1.4503e-06, 6.1457e-05, -6.9807e-06, 3.4977e-07, -8.4279e-09, 7.9235e-11),
    11: (-0.6521, -0.0037033, 0.00014538, -2.6611e-05, 1.652e-06, -4.6468e-08, 6.2417e-10, -3.2837e-12),
    12: (-2.228, 0.021485, -0.0020199, 0.00010511, -3.3319e-06, 6.3021e-08, -6.5304e-10, 2.8439e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-56.0598, 1.3956, 1.54),  # 1
    (2.7827, 2.8256, None),
    (4.0447, 2.288, 1.65),
    (4.9708, 2.1736, None),
    (9.893, 2.6373, 1.55),  # 5
    (-4.908, 0.472, None),
    (-226.5752, 2.65, 1.53),
    (-4.33, 0.05, None),
    (-6.08, 0.8, 1.67),
    (19.6642, 1.9943, None),  # 10
    (4.4758, 2.5051, 1.54),
    (-5.6397, 0.5417, None),
    (0.0, 0.3, 1.52),
    (0.0, 1.37, None),  # 14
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
