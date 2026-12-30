"""Miniature camera lens, 6 elements, 4.856 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.2677, 0.0016924, 0.011989, -0.013615, 0.0085973, -0.0021572, 0.0, 0.0),
    2: (-6.1391, -0.05109, 0.021473, -0.027861, 0.032634, -0.017473, 0.0033567, 0.0),
    3: (4.9364, -0.085973, -0.037033, 0.12124, -0.10376, 0.053518, -0.017492, 0.0029762),
    4: (5.2025, -0.041706, -0.039884, 0.17463, -0.27411, 0.28045, -0.16038, 0.038875),
    5: (2.6132, 0.0067816, -0.018419, 0.023839, -0.13795, 0.19881, -0.12655, 0.030636),
    6: (2.0044, -0.27625, 0.58363, -0.78562, 0.60787, -0.27854, 0.066252, -0.0053943),
    7: (-28.103, -0.23123, 0.36331, -0.40121, 0.27828, -0.12801, 0.035437, -0.004256),
    8: (-13.208, -0.12608, 0.082317, -0.039002, 0.0066961, 0.00084797, -0.00031055, 1.334e-05),
    9: (-57.397, -0.012046, -0.035256, 0.029768, -0.013203, 0.0027647, -0.0002101, 0.0),
    10: (-0.90375, 0.028407, -0.029825, 0.01527, -0.0028968, 0.00014097, 1.7309e-05, -1.5981e-06),
    11: (1.3837, -0.1246, 0.051093, -0.010914, 0.001642, -0.00017217, 1.0815e-05, -2.9572e-07),
    12: (-13.0, -0.068355, 0.024081, -0.0057589, 0.00085942, -7.9044e-05, 4.0343e-06, -8.5201e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.896, 0.921, 1.5444),  # 1
    (4.36, 0.113, None),
    (4.212, 0.246, 1.67),
    (3.562, 0.461, None),
    (-18.41, 0.3, 1.5444),  # 5
    (10.104, 0.071, None),
    (2.817, 0.434, 1.6153),
    (3.618, 0.443, None),
    (32.244, 0.626, 1.5444),
    (-2.255, 0.658, None),  # 10
    (-5.743, 0.435, 1.5438),
    (2.548, 0.34, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.444, None),  # 14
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
