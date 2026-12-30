"""Miniature camera lens, 6 elements, 4.642 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.22842, 0.0056157, 0.0068386, -0.023404, 0.0016281, 0.0028988, 0.017378, -0.018762),
    2: (181.11, -0.10978, 0.11967, -0.03746, -0.049463, 0.0026714, 0.01368, -0.0036322),
    3: (51.336, -0.14829, 0.203, -0.060596, -0.045754, -0.0073572, 0.014555, 0.0064286),
    4: (4.1261, -0.067617, 0.1023, -0.028461, 0.0025259, -0.042275, 0.043158, -0.0097686),
    5: (0.0, -0.1172, -0.02875, -0.0085063, -0.015259, 0.04966, 0.00032178, -0.0076597),
    6: (-9.1509, -0.092086, -0.040702, 0.011055, 0.021487, -0.0078153, 0.0062468, 0.00080717),
    7: (-73.897, -0.10605, 0.07623, -0.013843, -0.0018656, 0.0014648, -0.0014444, 0.0003298),
    8: (-32.494, -0.11347, 0.060745, -0.00232, -0.0023906, -0.00033003, 0.00012958, 5.4665e-06),
    9: (-4.3263, -0.071925, 0.0038189, 0.00023257, -0.00096759, 0.00059599, -0.00018792, 2.3164e-05),
    10: (0.0, 0.025189, -0.030081, 0.0090092, -0.0015506, 0.00017534, -1.5242e-05, 5.6006e-07),
    11: (-1.8859, 0.021673, -0.015743, 0.0058098, -0.00099064, 8.9652e-05, -4.2286e-06, 8.3854e-08),
    12: (-11.264, 0.0064546, -0.00815, 0.0026466, -0.00051351, 5.2527e-05, -2.6667e-06, 6.0155e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.714, 0.62, 1.5439),  # 1
    (18.197, 0.056, None),
    (9.744, 0.249, 1.6448),
    (3.267, 0.541, None),
    (40.089, 0.207, 1.713),  # 5
    (-20.781, 0.326, None),
    (-5.113, 0.419, 1.6355),
    (-11.588, 0.374, None),
    (3.209, 0.696, 1.5352),
    (-10.468, 0.66, None),  # 10
    (-1.303, 0.251, 1.5352),
    (-7.998, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.24, None),  # 14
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
