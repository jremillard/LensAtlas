"""Miniature camera lens, 6 elements, 4.75 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.28134, 0.0036891, 0.0060085, -0.013594, 0.025035, -0.029427, 0.021973, -0.010174, 0.0026598, -0.00030677),
    3: (9.5306, -0.034115, 0.0057173, 0.026459, -0.081463, 0.12098, -0.10548, 0.05393, -0.014985, 0.0017421),
    4: (9.8234, -0.070454, 0.021262, -0.021225, 0.091718, -0.19528, 0.23019, -0.15645, 0.057417, -0.0088757),
    5: (6.6281, -0.054686, 0.041607, -0.18074, 0.64348, -1.2789, 1.5086, -1.0472, 0.3946, -0.062034),
    6: (35.968, -0.050478, 0.035861, -0.16821, 0.31122, -0.36376, 0.24675, -0.078692, 0.004642, 0.0044055),
    7: (99.0, -0.092017, 0.0329, 0.040827, -0.28532, 0.48167, -0.44567, 0.247, -0.07676, 0.010261),
    8: (-59.379, -0.16489, 0.076843, -0.01061, -0.040284, -0.019923, 0.084005, -0.061832, 0.018792, -0.0021256),
    9: (-99.0, -0.071628, -0.078251, 0.19521, -0.24099, 0.17747, -0.077758, 0.019979, -0.0027943, 0.00016493),
    10: (-89.531, 0.038123, -0.073453, 0.082875, -0.062144, 0.030008, -0.0092386, 0.0017156, -0.00017251, 7.1651e-06),
    11: (-1.5231, 0.087098, -0.081249, 0.04583, -0.020268, 0.0050357, -0.00072951, 6.104e-05, -2.7319e-06, 5.1566e-08),
    12: (-0.40223, -0.11898, 0.0044834, -0.0063016, 0.00038352, -1.0468e-05, 1.2364e-05, -1.8133e-06, 1.1689e-07, -2.8702e-09),
    13: (-9.4025, -0.080404, 0.039307, -0.014878, 0.0040209, -0.00075256, 9.2056e-05, -6.903e-06, 2.8667e-07, -5.0485e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.63, None),  # 1
    (1.853, 0.876, 1.497),
    (6.07, 0.178, None),
    (4.45, 0.281, 1.67),
    (3.616, 0.419, None),  # 5
    (77.109, 0.42, 1.5444),
    (33.236, 0.167, None),
    (8.398, 0.36, 1.6153),
    (5.213, 0.3, None),
    (6.401, 0.793, 1.5346),  # 10
    (-2.078, 0.37, None),
    (-5.044, 0.476, 1.5444),
    (1.923, 0.4, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.44, None),  # 15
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
