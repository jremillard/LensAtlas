"""Miniature camera lens, 7 elements, 4.594 mm, f/1.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.9474, 0.01532, 0.01685, -0.037, 0.06054, -0.0609, 0.03661, -0.0123, 0.0017, 0.0),
    2: (-30.447, -0.1419, 0.43283, -0.798, 0.97201, -0.7804, 0.38946, -0.1078, 0.01244, 0.0),
    3: (6.01402, -0.1777, 0.51041, -0.9603, 1.25601, -1.0984, 0.60482, -0.1853, 0.02373, 0.0),
    4: (-0.421, -0.0597, 0.1562, -0.2512, 0.29455, -0.2097, 0.07608, -0.0015, -0.0042, 0.0),
    6: (0.0, -0.0469, 0.01011, -0.0076, -0.0395, 0.08831, -0.0878, 0.04425, -0.0087, 0.0),
    7: (0.0, -0.116, 0.09293, -0.2202, 0.37209, -0.3982, 0.24503, -0.0797, 0.01043, 0.0),
    8: (-7.5, -0.1862, 0.04273, -0.0355, -0.0447, 0.21236, -0.2603, 0.13349, -0.0249, 0.0),
    9: (-43.343, -0.1172, 0.0133, 0.00326, -0.0126, 0.03781, -0.0404, 0.01766, -0.0026, 0.0),
    10: (-44.496, -0.0891, 0.14043, -0.1469, 0.09433, -0.0347, 0.00517, 0.00026, -0.0001, 0.0),
    11: (-1.6506, 0.07781, -0.0605, 0.03731, -0.0172, 0.00587, -0.0013, 0.00015, -7e-06, 0.0),
    12: (2.03896, 0.16692, -0.1825, 0.11151, -0.0456, 0.01136, -0.0016, 0.00012, -4e-06, 0.0),
    13: (-0.4347, 0.15501, -0.1544, 0.08127, -0.0271, 0.00578, -0.0008, 5.4e-05, -2e-06, 0.0),
    14: (-2.5068, -0.0042, -0.0908, 0.05928, -0.017, 0.00273, -0.0003, 1.3e-05, -3e-07, 0.0),
    15: (-1.4448, -0.1279, 0.04264, -0.0109, 0.00223, -0.0004, 4e-05, -3e-06, 1.2e-07, -2e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.900246, 0.745113, 1.546),  # 1
    (12.01797, 0.031785, None),
    (7.105147, 0.228148, 1.667),
    (3.509972, 0.348758, None),
    (0.0, 0.0, None),  # 5
    (24.3886, 0.459414, 1.546),
    (62.53356, 0.180582, None),
    (11.10403, 0.28, 1.667),
    (13.72056, 0.379284, None),
    (-4.77188, 0.546513, 1.546),  # 10
    (-1.71685, 0.051852, None),
    (-6.60097, 0.558512, 1.546),
    (-4.17937, 0.372518, None),
    (-4.57649, 0.414815, 1.546),
    (2.2, 0.141964, None),  # 15
    (0.0, 0.114074, 1.518),
    (0.0, 0.746675, None),  # 17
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
