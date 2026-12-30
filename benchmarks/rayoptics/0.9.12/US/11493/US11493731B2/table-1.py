"""Miniature camera lens, 6 elements, 4.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.4623, -0.020654, 0.099813, -0.46267, 1.3165, -2.4168, 2.8586, -2.098, 0.86876, -0.15472),
    2: (53.6006, -0.081455, 0.45637, -1.3535, 3.2167, -5.9473, 8.0665, -7.3275, 3.9132, -0.92602),
    3: (1.328, -0.16639, 0.50861, -1.1825, 2.28, -3.8242, 5.4921, -5.8224, 3.7176, -1.0493),
    4: (2.3977, -0.14579, 0.15925, -0.14604, -0.30112, 0.71166, 0.27449, -2.4301, 2.8553, -1.1258),
    5: (0.0, 0.0093836, -0.18393, 0.80243, -2.09, 2.9321, -2.2114, 0.72507, 0.0, 0.0),
    6: (26.9167, -0.023849, -0.028819, 0.10116, -0.16003, 0.032623, -0.0020248, 0.0056948, 0.0, 0.0),
    7: (48.0022, -0.1389, -0.0020358, 0.10722, -0.14494, 0.18239, -0.23906, 0.11554, 0.0, 0.0),
    8: (-86.1712, -0.1169, -0.041245, -0.0097302, 0.017842, -0.0019741, -0.0014455, 0.0036581, 0.0, 0.0),
    9: (6.0007, 0.087183, -0.24667, 0.85391, -2.247, 3.4946, -3.4576, 2.1617, -0.77373, 0.11997),
    10: (-1.5502, 0.088217, -0.16366, 0.47124, -0.75286, 0.68146, -0.36755, 0.1175, -0.020587, 0.0015236),
    11: (-7.1865, -0.009014, 0.0013641, 4.3495e-05, -3.4864e-06, -5.4808e-07, -1.9178e-08, 3.8623e-09, 0.0, 0.0),
    12: (7.3088, -0.021625, 0.0020854, -0.00024296, -8.8597e-06, 9.6611e-07, 1.1333e-07, -6.0665e-09, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6027, 0.6748, 1.55),  # 1
    (9.7607, 0.04, None),
    (3.136, 0.23, 1.67),
    (1.9074, 0.2129, None),
    (20.3073, 0.3798, 1.55),  # 5
    (-13.6423, 0.1547, None),
    (-7.517, 0.3396, 1.67),
    (-58.6254, 0.2406, None),
    (-3.2793, 0.4118, 1.65),
    (-1.6948, 1.1072, None),  # 10
    (-2.2787, 0.3, 1.54),
    (9.5395, 0.2226, None),
    (0.0, 0.4121, 1.52),
    (0.0, 0.2039, None),  # 14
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
