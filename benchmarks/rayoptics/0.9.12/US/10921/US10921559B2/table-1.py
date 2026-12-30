"""Miniature camera lens, 5 elements, 4.15 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-1.3893, 0.0067023, 0.0023208, -0.0017264, 0.00026033, 0.00010806, -2.6534e-05, -1.0213e-05, 0.0, 0.0),
    3: (0.0, -0.00013894, -0.0078632, 0.004929, -0.0024302, 0.00020504, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -0.008362, -0.049907, 0.059183, -0.051623, 0.023988, -0.0060692, 0.00058357, 0.0, 0.0),
    5: (10.5843, -0.029484, 0.01708, -0.03249, 0.0224, -0.010689, 0.002791, -0.00030149, 0.0, 0.0),
    6: (0.0, -0.1157, 0.12672, -0.11433, 0.061601, -0.01842, 0.0020905, 0.0, 0.0, 0.0),
    7: (0.0, -0.15755, 0.077283, 0.0083797, -0.061712, 0.046558, -0.015156, 0.0017308, 0.00013237, -3.0833e-05),
    8: (0.0, -0.089066, 0.041769, -0.032736, 0.01753, -0.0065927, 0.0013509, -0.00010931, 0.0, 0.0),
    9: (0.0437, 0.016309, -0.0020132, 0.0001536, 8.3524e-05, 1.4589e-05, -3.6784e-06, 0.0, 0.0, 0.0),
    10: (-1.1277, 0.02137, 0.00073852, -6.544e-05, -1.2698e-05, 8.2656e-07, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, -0.0038646, 0.0023051, -0.00079045, 9.1052e-05, -4.7846e-06, 9.5023e-08, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.436, None),  # 1
    (2.6553, 0.6914, 1.84),
    (4.1813, 0.506, None),
    (6.9071, 0.4935, 1.53),
    (10.5342, 0.4649, None),  # 5
    (5.1666, 0.425, 1.53),
    (3.57, 0.2765, None),
    (3.4455, 0.7225, 1.53),
    (-2.7417, 0.7237, None),
    (-1.5672, 0.4119, 1.53),  # 10
    (-118.626, 0.05, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5244, None),  # 13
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
