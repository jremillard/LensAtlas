"""Miniature camera lens, 5 elements, 7.45 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.832, 0.03487, -0.0099, 0.03075, -0.05322, 0.05638, -0.03661, 0.01412, -0.00296, 0.00025),
    2: (1.7, -0.1524, 0.4125, -0.5156, 0.3029, 0.00475, -0.1264, 0.08044, -0.02201, 0.00233),
    3: (-8.333, -0.1752, 0.4285, -0.3103, -0.3492, 0.9765, -0.9441, 0.4765, -0.1247, 0.01334),
    4: (-3.176, -0.02762, 0.1335, -0.03617, -0.1321, -0.03469, 0.5911, -0.819, 0.4669, -0.09936),
    5: (1.7, 0.00651, -0.1392, 0.719, -2.324, 4.46, -5.272, 3.687, -1.374, 0.2041),
    6: (-68.9, 0.06766, -0.1346, 0.6933, -1.927, 3.211, -3.315, 2.056, -0.6973, 0.09884),
    7: (-3.247, -0.04579, 0.06882, -0.05229, 0.01757, -0.00766, 0.01484, -0.01152, 0.00359, -0.0004),
    8: (-1.864, 0.02071, 0.03011, -0.1352, 0.1542, -0.1096, 0.05712, -0.01974, 0.00379, -0.0003),
    9: (-2.026, 0.2419, -0.2527, 0.01145, 0.1493, -0.1264, 0.05343, -0.01308, 0.00178, -0.0001),
    10: (-1.698, 0.1738, -0.195, 0.04966, 0.06214, -0.0631, 0.02644, -0.00596, 0.00071, -4e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.839, 1.215, 1.54),  # 1
    (-42.581, 0.05, None),
    (10.971, 0.242, 1.66),
    (3.041, 1.549, None),
    (-5.647, 0.264, 1.54),  # 5
    (15.531, 1.196, None),
    (-3.896, 0.62, 1.66),
    (-2.18, 0.071, None),
    (-1.544, 0.384, 1.54),
    (-2.717, 0.355, None),  # 10
    (0.0, 0.11, None),
    (0.0, 0.345, None),  # 12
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
