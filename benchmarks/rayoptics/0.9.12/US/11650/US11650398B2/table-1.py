"""Miniature camera lens, 6 elements, 6.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.003287, -0.011068, 0.012798, -0.0091779, 0.0062666, -0.0041029, 0.0018761, -0.00047021, 4.7424e-05),
    2: (0.0, 0.0068057, -0.059096, 0.11418, -0.12117, 0.082044, -0.036749, 0.010825, -0.0019415, 0.00016019),
    3: (-0.1092, 0.013962, -0.056284, 0.13401, -0.1869, 0.17255, -0.10783, 0.042802, -0.0094782, 0.00085365),
    4: (-8.7584, -0.037133, 0.04514, 0.0047866, -0.089016, 0.10702, -0.059021, 0.01666, -0.0024444, 0.00017285),
    5: (22.5959, -0.033356, 0.050681, 0.035999, -0.16588, 0.19982, -0.11565, 0.03262, -0.0036421, 0.0),
    6: (3.6925, -0.0029246, 0.040171, -0.082081, 0.32249, -0.80143, 1.1855, -1.0106, 0.46333, -0.089292),
    8: (-30.6223, -0.0584, -0.063285, 0.22537, -0.4042, 0.53056, -0.4759, 0.28441, -0.10062, 0.015549),
    9: (58.9432, -0.05993, -0.080331, 0.27089, -0.53362, 0.73284, -0.65547, 0.36617, -0.11481, 0.015303),
    10: (23.155, 0.021534, -0.098167, 0.12375, -0.13956, 0.10888, -0.057201, 0.018506, -0.0032249, 0.00022914),
    11: (0.0, 0.030233, -0.067965, 0.053797, -0.033426, 0.013625, -0.003918, 0.00076108, -8.4729e-05, 3.9457e-06),
    12: (25.2094, -0.15883, 0.027824, 0.013372, -0.0096096, 0.0019434, -8.0815e-05, -1.9702e-05, 2.5132e-06, -8.6477e-08),
    13: (-6.2803, -0.14524, 0.06118, -0.018351, 0.0036757, -0.00049915, 4.2908e-05, -2.1361e-06, 5.387e-08, -4.9377e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.7793, 0.3428, 1.55),  # 1
    (3.4522, 0.12, None),
    (2.073, 0.7824, 1.55),
    (11.7408, 0.0545, None),
    (7.3316, 0.342, 1.67),  # 5
    (2.8606, 0.3101, None),
    (0.0, 0.461, None),
    (14.2932, 0.2375, 1.55),
    (12.1401, 0.8662, None),
    (-8.6492, 0.4802, 1.67),  # 10
    (-4.4132, 0.6305, None),
    (10.745, 0.3563, 1.55),
    (2.4704, 1.0029, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.3137, None),  # 15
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
