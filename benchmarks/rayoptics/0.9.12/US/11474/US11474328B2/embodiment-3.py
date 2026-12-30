"""Miniature camera lens, 6 elements, 4.829 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.75327, 0.019904, -0.0075475, 0.036064, -0.052565, 0.039894, -0.014608, 0.001754),
    3: (47.594, -0.13458, 0.27358, -0.42957, 0.47328, -0.35073, 0.14967, -0.027908),
    4: (97.59, -0.149, 0.39168, -0.67451, 0.84203, -0.69309, 0.32701, -0.065734),
    5: (-20.645, -0.014717, 0.26902, -0.66676, 1.0976, -1.1048, 0.61033, -0.14007),
    6: (58.15, -0.13088, 0.13689, -0.38154, 0.58856, -0.61094, 0.35525, -0.082166),
    7: (86.079, -0.14259, 0.18572, -0.37008, 0.44629, -0.32899, 0.13332, -0.017988),
    8: (-31.03, -0.1942, 0.17214, -0.11898, 0.041988, -0.0018999, -0.002021, 0.00029834),
    9: (-9.1547, -0.18731, 0.10009, -0.043308, 0.0013731, 0.0071015, -0.0022536, 0.00020118),
    10: (-0.021427, -0.013461, -0.023009, 0.020346, -0.014537, 0.0039992, -0.00040554, 1.2019e-05),
    11: (-4.6541, 0.032478, -0.01369, 0.019712, -0.017002, 0.0060042, -0.00095198, 5.6802e-05),
    12: (-0.6652, 0.055123, -0.036427, 0.016275, -0.0035107, 0.00040979, -2.513e-05, 6.4335e-07),
    13: (-92.216, -0.010837, -0.0039768, 0.0017257, -0.00036822, 4.2613e-05, -2.4396e-06, 5.3908e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.549, None),  # 1
    (1.753, 0.878, 1.54),
    (8.815, 0.05, None),
    (11.92, 0.241, 1.67),
    (3.948, 0.363, None),  # 5
    (626.713, 0.231, 1.67),
    (27478.857, 0.374, None),
    (5.953, 0.366, 1.54),
    (3.384, 0.288, None),
    (7.88, 0.57, 1.54),  # 10
    (-2.189, 0.743, None),
    (-1.864, 0.45, 1.54),
    (8.226, 0.308, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.41, None),  # 15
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
