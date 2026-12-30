"""Miniature camera lens, 6 elements, 3.5301 mm, f/1.8628. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.1124, -0.00934, -0.008422, 0.06225, -0.229, 0.2899, -0.1595, 0.0, 0.0, 0.0),
    2: (35.114, -0.1924, 0.2967, -0.3819, 0.2663, -0.1288, 0.0, 0.0, 0.0, 0.0),
    3: (32.2921, -0.2839, 0.6151, -0.6667, 0.413, -0.08878, 0.0, 0.0, 0.0, 0.0),
    4: (7.6913, -0.1792, 0.3867, -0.3632, 0.09543, 0.05039, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -0.1262, 0.04284, -1.144, 3.139, -4.881, 2.87, 0.0, 0.0, 0.0),
    6: (0.0, 0.05813, -0.2911, 0.5745, -2.631, 5.461, -5.703, 2.504, 0.0, 0.0),
    8: (66.847, -0.1412, 0.1674, -0.4577, 1.06, -1.094, 0.5188, -0.0938, 0.0, 0.0),
    9: (10.0, 0.01913, -0.1773, 0.4209, -1.211, 1.851, -1.643, 0.8553, -0.2383, 0.02719),
    10: (-13.137, 0.02924, 0.2292, -0.4964, 0.4293, -0.2142, 0.06594, -0.0116, 0.0008821, 0.0),
    11: (1.9437, -0.08438, 0.04123, -0.00522, 0.003195, -0.001812, 0.0003818, -2.775e-05, 0.0, 0.0),
    12: (-10.301, -0.126, 0.07375, -0.03897, 0.01481, -0.003561, 0.0004663, -2.483e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3129, 0.6273, 1.54),  # 1
    (6.1485, 0.0752, None),
    (5.6859, 0.22, 1.66),
    (2.522, 0.2246, None),
    (85.1283, 0.2917, 1.54),  # 5
    (-4.7631, 0.079, None),
    (-4.4648, 0.2307, 1.66),
    (-12.9512, 0.3427, None),
    (10.7984, 0.6029, 1.54),
    (-1.4275, 0.1184, None),  # 10
    (-4.1032, 0.3964, 1.53),
    (1.2652, 0.2, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.530625, None),  # 14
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
