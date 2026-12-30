"""Miniature camera lens, 7 elements, 4.256 mm, f/1.581. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-7.5279, 0.0685, -0.0723, 0.0313, -0.0131, -0.0097, 0.0144, -0.0054, 0.0007, 0.0),
    2: (-19.893, -0.0114, -0.0921, 0.0405, 0.0318, -0.0345, 0.0116, -0.001, -0.0002, 0.0),
    3: (-0.0142, -0.0359, -0.0288, -0.0087, 0.0581, 0.0053, -0.0505, 0.0291, -0.0054, 0.0),
    4: (0.0, 0.0225, -0.1301, 0.1638, -0.0413, -0.1012, 0.1103, -0.0452, 0.0067, 0.0),
    5: (-6.2325, -0.061, -0.0037, -0.0472, 0.3094, -0.5229, 0.4199, -0.1649, 0.0257, 0.0),
    6: (0.4782, -0.092, 0.0962, -0.1588, 0.2881, -0.3518, 0.2616, -0.1062, 0.0192, 0.0),
    7: (0.0, -0.0151, -0.0532, 0.0425, 0.0094, -0.0356, 0.0085, 0.009, -0.0039, 0.0),
    8: (0.0, -0.0101, -0.0934, 0.0497, 0.0399, -0.0661, 0.0321, -0.0053, 0.0, 0.0),
    9: (-49.08, 0.1451, -0.2207, 0.1683, -0.1105, 0.058, -0.0226, 0.0051, -0.0005, 0.0),
    10: (-5.4303, -0.0164, 0.0172, -0.0595, 0.0534, -0.0275, 0.0084, -0.0014, 0.0001, 0.0),
    11: (-1.136, 0.0251, -0.1801, 0.1935, -0.1377, 0.0586, -0.014, 0.0017, -9e-05, 0.0),
    12: (0.0272, -0.1034, 0.0166, 3e-05, -0.0063, 0.0037, -0.0009, 0.0001, -5e-06, 0.0),
    13: (-0.8, -0.4195, 0.2062, -0.0728, 0.0211, -0.0048, 0.0007, -8e-05, 4e-06, -1e-07),
    14: (-1.3207, -0.2931, 0.1671, -0.0741, 0.0239, -0.0053, 0.0008, -7e-05, 4e-06, -8e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.1022, 0.4835, 1.546),  # 1
    (3.3563, 0.1357, None),
    (3.0907, 0.6198, 1.546),
    (-13.9876, 0.02, None),
    (4.8553, 0.2, 1.679),  # 5
    (2.3669, 0.5599, None),
    (-2272.1286, 0.3012, 1.679),
    (-7278.4262, 0.1848, None),
    (3.3546, 0.2946, 1.546),
    (3.5201, 0.2604, None),  # 10
    (3.4723, 0.3932, 1.679),
    (2.7354, 0.1549, None),
    (1.557, 0.5518, 1.537),
    (1.3661, 0.2501, None),
    (0.0, 0.11, 1.519),  # 15
    (0.0, 0.6646, None),  # 16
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
