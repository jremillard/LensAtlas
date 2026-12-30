"""Miniature camera lens, 7 elements, 4.176 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.85188, -0.020555, 0.032089, -0.08858, 0.10031, -0.069292, 0.021951, 0.00011233, -0.0010314, 1.6175e-05),
    2: (-150.0, -0.042818, -0.0039808, 0.0076075, 0.0015654, -0.00053033, -0.00039676, 2.5394e-05, 0.0001978, 8.8623e-06),
    3: (-85.633, -0.021316, -4.2773e-05, 0.022471, -0.024957, 0.024212, -0.0068289, -0.0060551, 0.0036688, -0.0004126),
    4: (-305.27, -0.079049, 0.10725, -0.15797, 0.12091, -0.048625, 0.0090259, -0.0012379, 0.00042178, -1.2664e-05),
    5: (-8.59, -0.17076, 0.25627, -0.31251, 0.28314, -0.14705, 0.023459, 0.020914, -0.013129, 0.0022909),
    6: (1.8514, -0.17029, 0.23168, -0.36496, 0.46374, -0.3659, 0.14872, -0.02246, 0.0051202, -0.0034434),
    7: (33.669, -0.05896, -0.010659, -0.01817, 0.021594, -0.021792, 0.0026742, 0.0019154, 0.0016328, -0.00028649),
    8: (129.99, -0.083104, 0.049998, -0.067976, 0.02927, 0.013034, -0.016214, 0.0042283, -7.309e-05, 5.456e-06),
    9: (-0.6142, 0.072525, 0.0073848, -0.098844, 0.1312, -0.063986, 0.010676, 1.4202e-06, 0.00024754, -0.0001253),
    10: (-0.023697, 0.083382, -0.095053, 0.080012, -0.035569, 0.011414, -0.0019781, 1.4296e-05, -5.2666e-05, 2.2375e-05),
    11: (-9.2303, 0.057296, -0.097983, 0.060108, -0.028698, 0.0067792, -0.00038724, -3.1162e-05, -1.9242e-05, 4.2304e-06),
    12: (-24.251, 0.059407, -0.044369, 0.0083045, -0.0005222, 2.2945e-05, -2.5263e-06, -1.8446e-07, -1.7583e-08, 6.6033e-09),
    13: (2.3384, -0.20747, 0.080529, -0.014892, 0.0014027, -3.8253e-05, -4.1386e-06, 2.7815e-07, 2.2774e-09, -2.3954e-10),
    14: (-0.63814, -0.18679, 0.079571, -0.027268, 0.0060976, -0.00083151, 6.5237e-05, -2.807e-06, 7.7877e-08, -2.156e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.152, 0.496, 1.545),  # 1
    (6.353, 0.072, None),
    (5.389, 0.479, 1.5264),
    (-87.862, 0.044, None),
    (4.07, 0.201, 1.64),  # 5
    (2.192, 0.507, None),
    (8.184, 0.461, 1.545),
    (-15.959, 0.193, None),
    (-1.83, 0.336, 1.64),
    (-2.093, 0.038, None),  # 10
    (2.19, 0.484, 1.545),
    (2.79, 0.519, None),
    (6.27, 0.707, 1.5346),
    (1.875, 0.432, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.143, None),  # 16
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
