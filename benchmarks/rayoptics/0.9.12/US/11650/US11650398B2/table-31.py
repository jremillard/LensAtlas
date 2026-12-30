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
    1: (0.0, -0.010339, -0.0082232, 0.00046563, 0.015752, -0.021225, 0.01334, -0.004383, 0.00070038, -4.1349e-05),
    2: (0.0, -0.002791, -0.054665, 0.11854, -0.11962, 0.071072, -0.027301, 0.0079844, -0.0018605, 0.00022321),
    3: (0.1114, 0.0065013, -0.047303, 0.1177, -0.13289, 0.085232, -0.033621, 0.0083096, -0.001127, 2.5485e-05),
    4: (-97.24, -0.03515, 0.042823, -0.00078214, -0.066352, 0.071328, -0.026726, -0.00053704, 0.0025838, -0.00044822),
    5: (98.8687, -0.034986, 0.061721, 0.077839, -0.30544, 0.39232, -0.25379, 0.082738, -0.010841, 0.0),
    6: (4.8003, -0.028109, 0.10929, -0.28754, 0.94161, -2.0556, 2.7413, -2.1358, 0.89444, -0.15587),
    8: (74.8142, -0.096751, -0.050477, 0.54599, -1.6665, 3.2153, -3.8511, 2.7876, -1.1167, 0.18967),
    9: (93.9041, -0.086343, -0.04106, 0.39882, -1.0681, 1.7944, -1.8675, 1.1736, -0.40723, 0.059601),
    10: (36.7512, -0.0091515, -0.085604, 0.10646, -0.10203, 0.064297, -0.026696, 0.0065601, -0.00080026, 3.3501e-05),
    11: (0.0, 0.016579, -0.10069, 0.11402, -0.086122, 0.04274, -0.014055, 0.0028593, -0.00031788, 1.4603e-05),
    12: (68727985.4748, -0.19228, 0.062433, 0.015646, -0.019531, 0.0063688, -0.0010213, 8.7454e-05, -3.7928e-06, 6.4387e-08),
    13: (-17.5441, -0.13814, 0.072057, -0.022426, 0.0041323, -0.00046226, 2.9161e-05, -8.5677e-07, 2.808e-09, 2.5688e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.7619, 0.3428, 1.55),  # 1
    (3.8022, 0.12, None),
    (2.485, 0.816, 1.55),
    (-355.78, 0.1257, None),
    (39.4968, 0.342, 1.67),  # 5
    (4.1641, 0.2455, None),
    (0.0, 0.356, None),
    (13.5935, 0.2375, 1.55),
    (12.3527, 1.1007, None),
    (-10.309, 0.5627, 1.67),  # 10
    (-4.4624, 0.4593, None),
    (-17577.9947, 0.3, 1.55),
    (2.7216, 0.9782, None),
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
