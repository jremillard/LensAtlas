"""Miniature camera lens, 6 elements, 4.3 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.6474, -0.0101, -0.0218, 0.1693, -0.996, 2.9863, -5.1975, 5.2119, -2.7896, 0.6163),
    2: (-4.3916, -0.0372, -0.2987, 1.4675, -6.0858, 15.2913, -23.2552, 21.8073, -11.5621, 2.5959),
    3: (-9.7064, -0.0242, -0.2478, 0.9634, -3.2083, 6.2887, -6.2879, 3.0399, -0.3913, -0.1704),
    4: (0.0, 0.0203, -0.35, 1.3649, -4.1747, 9.5134, -14.4485, 13.5246, -7.0311, 1.5398),
    5: (45.3592, -0.0074, -0.3019, 0.9619, -2.2282, 3.0782, -1.6729, -1.3973, 2.4726, -1.0126),
    6: (-10.189, 0.0443, -0.0719, 0.238, -0.6946, 1.4011, -1.8253, 1.5037, -0.7019, 0.1418),
    7: (0.0, -0.0109, -0.1483, 0.2493, -0.0478, -0.3973, 0.6617, -0.5108, 0.2014, -0.0329),
    8: (0.0, 0.0292, -0.2429, 0.3631, -0.3076, 0.1699, -0.0556, 0.0078, 0.0003, -0.0001),
    9: (0.0, 0.1354, -0.1997, 0.1604, -0.1176, 0.0652, -0.0237, 0.0051, -0.0006, 2.4578e-05),
    10: (0.0, -0.0883, 0.2353, -0.2753, 0.1769, -0.0724, 0.0194, -0.0033, 0.0003, -1.4192e-05),
    11: (-7.0318, -0.15, 0.0673, -0.0043, -0.015, 0.0081, -0.002, 0.0003, -1.6733e-05, 4.5655e-07),
    12: (-3.7749, -0.1095, 0.052, -0.0176, 0.0036, -0.0005, 4.7608e-05, -4.2221e-06, 2.7074e-07, -7.9675e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7756, 0.4404, 1.546),  # 1
    (2.3073, 0.0575, None),
    (3.0543, 0.4458, 1.546),
    (-12.2949, 0.0315, None),
    (6.7924, 0.24, 1.656),  # 5
    (2.8878, 0.4672, None),
    (-75.0793, 0.3164, 1.656),
    (-49.6989, 0.3572, None),
    (10.4101, 0.5948, 1.546),
    (7.6242, 0.2333, None),  # 10
    (1.5407, 0.7258, 1.546),
    (1.2941, 0.33, None),
    (0.0, 0.21, None),
    (0.0, 0.72, None),  # 14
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
