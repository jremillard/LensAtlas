"""Miniature camera lens, 7 elements, 4.589 mm, f/1.599. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.1385, 0.0141, 0.023, -0.0501, 0.0713, -0.0603, 0.0298, -0.0079, 0.0009, 0.0),
    2: (12.673, -0.0899, 0.0792, -0.0381, -0.0163, 0.0343, -0.0229, 0.0077, -0.0011, 0.0),
    3: (9.9647, -0.1473, 0.1118, 0.0661, -0.2646, 0.2998, -0.1775, 0.0556, -0.0072, 0.0),
    4: (-0.5888, -0.076, 0.0676, 0.0602, -0.1804, 0.1698, -0.0679, 0.0057, 0.0025, 0.0),
    5: (0.0, -0.0278, 0.0424, -0.1578, 0.2776, -0.3017, 0.1871, -0.0609, 0.0081, 0.0),
    6: (-99.0, -0.0505, 0.0344, -0.0587, 0.0428, 0.0016, -0.0357, 0.0253, -0.0056, 0.0),
    7: (0.0, -0.138, 0.0096, 0.0579, -0.2108, 0.3235, -0.2566, 0.1009, -0.0155, 0.0),
    8: (0.0, -0.1363, 0.1001, -0.1765, 0.2075, -0.1546, 0.071, -0.0193, 0.0025, 0.0),
    9: (0.0, -0.2113, 0.2288, -0.2271, 0.1631, -0.0851, 0.0308, -0.0071, 0.0008, 0.0),
    10: (-62.082, -0.1439, 0.0555, -0.0007, -0.029, 0.0245, -0.009, 0.0016, -0.0001, 0.0),
    11: (-21.515, 0.0047, -0.0144, 0.0029, -0.0019, 0.0006, -8e-05, 1e-06, 2e-07, 0.0),
    12: (-3.7544, 0.1035, -0.0491, 0.0125, -0.0024, 0.0003, -2e-05, -3e-07, 9e-08, 0.0),
    13: (-11.142, -0.0315, -0.0345, 0.0239, -0.0062, 0.0009, -7e-05, 3e-06, -5e-08, 0.0),
    14: (-1.2542, -0.091, 0.025, -0.0054, 0.0009, -0.0001, 1e-05, -1e-06, 6e-08, -1e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9701, 0.92, 1.546),  # 1
    (6.1422, 0.0762, None),
    (5.3743, 0.2, 1.677),
    (3.5472, 0.348, None),
    (10.0771, 0.3764, 1.546),  # 5
    (25.5187, 0.164, None),
    (5.8924, 0.2, 1.667),
    (4.6147, 0.2547, None),
    (5.094, 0.2295, 1.619),
    (4.3859, 0.3402, None),  # 10
    (4.9999, 0.7714, 1.546),
    (-1.8739, 0.3896, None),
    (-2.1172, 0.3, 1.546),
    (2.8301, 0.18, None),
    (0.0, 0.21, None),  # 15
    (0.0, 0.6368, None),  # 16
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
