"""Miniature camera lens, 6 elements, 5.422 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.39907, -0.018979, 0.12879, -0.3329, 0.53784, -0.55144, 0.36018, -0.14525, 0.032973, -0.0032359),
    2: (-7.0223, -0.049686, 0.064066, -0.063304, 0.032875, 0.0074932, -0.024083, 0.015434, -0.0044099, 0.00047207),
    3: (64.396, -0.086697, 0.20177, -0.39901, 0.65862, -0.76471, 0.5868, -0.28147, 0.076404, -0.0089609),
    4: (2.3529, -0.095594, 0.53604, -1.9867, 4.959, -7.8838, 7.9417, -4.9049, 1.695, -0.25076),
    5: (-63.788, -0.05386, -0.029676, 0.24068, -0.6895, 1.0569, -0.98053, 0.55142, -0.17571, 0.024906),
    6: (-43.431, -0.097135, 0.18908, -0.55693, 1.0744, -1.3523, 1.0645, -0.50301, 0.1295, -0.013779),
    7: (-52.053, -0.12327, -0.0020207, 0.18506, -0.33644, 0.32489, -0.19505, 0.072377, -0.015286, 0.0014176),
    8: (41.83, -0.13234, 0.039701, 0.035053, -0.060434, 0.043274, -0.017395, 0.0040193, -0.00049857, 2.5742e-05),
    9: (1.8661, -0.010884, -0.036075, 0.027235, -0.014054, 0.0043885, -0.00079632, 8.3104e-05, -4.6557e-06, 1.089e-07),
    10: (-3.5135, 0.059273, -0.053921, 0.0281, -0.010809, 0.0027551, -0.00043433, 4.0543e-05, -2.0525e-06, 4.3413e-08),
    11: (-1.0016, -0.09561, 0.034829, -0.0065604, 0.00091671, -0.00010629, 9.5662e-06, -5.8348e-07, 2.0724e-08, -3.2071e-10),
    12: (-20.085, -0.062141, 0.022287, -0.0060325, 0.0011506, -0.00014693, 1.1836e-05, -5.6287e-07, 1.4173e-08, -1.4281e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.857, 0.872, 1.5445),  # 1
    (8.352, 0.116, None),
    (17.359, 0.313, 1.6702),
    (4.145, 0.328, None),
    (10.039, 0.412, 1.5849),  # 5
    (19.691, 0.327, None),
    (19.096, 0.32, 1.615),
    (14.66, 0.518, None),
    (5.472, 0.633, 1.545),
    (-7.083, 0.483, None),  # 10
    (-6.734, 0.484, 1.5433),
    (3.057, 0.15, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.827, None),  # 14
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
