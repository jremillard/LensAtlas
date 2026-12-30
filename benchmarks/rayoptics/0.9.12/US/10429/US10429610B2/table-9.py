"""Miniature camera lens, 6 elements, 4.285 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.54739, 0.00050147, -0.0068324, -0.023497, -0.0042466, -0.008314, 0.0081663, -0.010044),
    2: (13.168, -0.12736, 0.084639, -0.038075, -0.033065, 0.0091287, 0.0037696, -0.0037679),
    3: (31.921, -0.14871, 0.19752, -0.057311, -0.027017, 0.0083355, 0.012851, -0.0081207),
    4: (5.7595, -0.029041, 0.074, -0.025261, 0.018383, -0.034788, 0.04191, -0.01829),
    5: (0.0, -0.063622, -0.014976, -0.015067, -0.011804, 0.035787, -0.017509, 0.018875),
    6: (-28.969, -0.078071, -0.017736, 0.011707, 0.006539, -0.013478, 0.0091582, -0.0010926),
    7: (-31.845, -0.12452, 0.071637, -0.013787, -0.00026973, 0.002516, -0.0012755, 0.00010993),
    8: (-35.975, -0.12014, 0.059895, -0.0012821, -0.0021414, -0.00032226, 0.00011404, -1.653e-06),
    9: (-2.2251, -0.061851, 0.00099233, 0.0005069, -0.00093694, 0.00059735, -0.0001913, 1.87e-05),
    10: (0.0, 0.020557, -0.027882, 0.0089566, -0.0015926, 0.0001679, -1.6536e-05, 1.1553e-06),
    11: (-1.7591, 0.022183, -0.015705, 0.0058164, -0.00099042, 8.9635e-05, -4.2321e-06, 8.429e-08),
    12: (-12.574, 0.0048907, -0.0082606, 0.002655, -0.00051157, 5.2724e-05, -2.6558e-06, 5.9631e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.993, 0.437, 1.741),  # 1
    (6.889, 0.047, None),
    (7.058, 0.246, 1.6448),
    (3.213, 0.382, None),
    (-21.443, 0.754, 1.5439),  # 5
    (-4.27, 0.326, None),
    (-3.478, 0.304, 1.6355),
    (-12.097, 0.326, None),
    (3.686, 0.526, 1.741),
    (-26.489, 0.836, None),  # 10
    (-1.505, 0.262, 1.5352),
    (-8.796, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.165, None),  # 14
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
