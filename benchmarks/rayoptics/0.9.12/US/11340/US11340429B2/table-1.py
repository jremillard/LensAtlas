"""Miniature camera lens, 7 elements, 4.581 mm, f/1.769. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.97463355, 0.02265908, -0.02005842, 0.08977375, -0.1799874, 0.2023935, -0.1305061, 0.04460817, -0.006363449, 0.0),
    2: (2.7265552, -0.1436881, 0.4450862, -0.7679843, 0.8302972, -0.5762378, 0.2489534, -0.06112059, 0.006415029, 0.0),
    3: (5.3181041, -0.1946175, 0.5464988, -0.9802134, 1.20926, -1.000434, 0.5377071, -0.1672009, 0.02238722, 0.0),
    4: (-0.81830069, -0.07325349, 0.1985925, -0.3991959, 0.6625691, -0.7346325, 0.5126788, -0.1933849, 0.03012074, 0.0),
    5: (0.0, -0.04336935, -0.02828935, 0.14102, -0.3764246, 0.5216683, -0.4052469, 0.1701087, -0.02967476, 0.0),
    6: (0.0, -0.1183116, 0.1258003, -0.2607305, 0.3816499, -0.4016379, 0.2661672, -0.09922076, 0.01547326, 0.0),
    7: (-7.5000139, -0.2082927, 0.05661486, 0.0340601, -0.2025164, 0.3375127, -0.2984111, 0.1321041, -0.02261101, 0.0),
    8: (-43.342527, -0.1433677, 0.002767426, 0.1493929, -0.3189854, 0.3526149, -0.2199997, 0.07247591, -0.009552159, 0.0),
    9: (-30.495401, -0.1164023, 0.1622658, -0.1147126, 0.02297946, 0.01894595, -0.01579879, 0.004543649, -0.0004611882, 0.0),
    10: (-1.6048012, 0.07108085, -0.06278706, 0.08166769, -0.06614069, 0.02936744, -0.007101691, 0.0008744113, -4.28056e-05, 0.0),
    11: (0.090800267, 0.1733385, -0.2166672, 0.1493537, -0.069854, 0.02002274, -0.003250499, 0.0002734736, -9.264536e-06, 0.0),
    12: (-0.21904102, 0.1558529, -0.2019116, 0.1239284, -0.04868159, 0.01277329, -0.00210168, 0.0001915713, -7.283542e-06, 0.0),
    13: (-2.3550379, 0.003721264, -0.1276372, 0.08670531, -0.02632262, 0.004468156, -0.0004408471, 2.375185e-05, -5.426465e-07, 0.0),
    14: (-1.2830087, -0.136063, 0.04383381, -0.01020089, 0.001869071, -0.0002848334, 3.298421e-05, -2.58132e-06, 1.206876e-07, -2.544836e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.835227134, 0.757, 1.546),  # 1
    (14.02910742, 0.025, None),
    (5.338657962, 0.23, 1.667),
    (2.869255065, 0.359, None),
    (20.47879001, 0.412, 1.546),  # 5
    (96.0386119, 0.18, None),
    (14.00757029, 0.272, 1.667),
    (11.55923716, 0.368, None),
    (-4.493364206, 0.473, 1.546),
    (-1.582976522, 0.025, None),  # 10
    (-4.42065593, 0.576, 1.546),
    (-3.376062752, 0.354, None),
    (-4.39306147, 0.45, 1.546),
    (2.200566162, 0.5, None),
    (0.0, 0.21, 1.518),  # 15
    (0.0, 0.309, None),  # 16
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
