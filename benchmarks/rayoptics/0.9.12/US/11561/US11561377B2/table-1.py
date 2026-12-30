"""Miniature camera lens, 5 elements, 3.81 mm, f/1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.0089239, 0.14954, -0.90814, 3.5835, -9.1339, 14.988, -15.327, 8.902, -2.2551),
    2: (0.0, -0.1017, 0.055378, 2.2759, -13.802, 44.92, -89.824, 109.48, -74.604, 21.629),
    3: (0.0, -0.11192, 0.38008, 0.64146, -6.1677, 19.241, -32.965, 32.057, -15.885, 2.6263),
    4: (0.0, -0.0029535, 0.17142, 0.80509, -5.2805, 13.517, -11.847, -12.758, 34.391, -19.897),
    5: (0.0, -0.19094, -0.12667, 0.75841, -4.2307, 13.842, -29.536, 40.247, -32.34, 12.317),
    6: (0.0, -0.16198, 0.17203, -1.5288, 6.4486, -16.515, 26.207, -25.111, 13.328, -2.9917),
    7: (0.0, 0.0090155, -0.083306, 0.14715, -0.22374, 0.21624, -0.13539, 0.052614, -0.0112, 0.0009821),
    8: (-1.0, 0.1202, -0.11915, 0.1473, -0.11032, 0.051104, -0.015302, 0.0029253, -0.00032552, 1.5953e-05),
    9: (-1.0, -0.05572, -0.0004212, 0.05255, -0.030328, 0.0075728, -0.00081434, -8.5393e-06, 9.5621e-06, -6.0455e-07),
    10: (0.0, -0.18252, 0.12007, -0.06841, 0.029435, -0.0091599, 0.0019456, -0.00026675, 2.137e-05, -7.5903e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3607, 0.6069, 1.55),  # 1
    (10.6122, 0.0427, None),
    (24.9659, 0.23, 1.67),
    (3.0998, 0.3047, None),
    (-13.7144, 0.4131, 1.55),  # 5
    (-6.7966, 0.5753, None),
    (-391.8758, 0.5046, 1.55),
    (-1.7618, 0.4803, None),
    (-1.7438, 0.315, 1.54),
    (3.4469, 0.3064, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.3811, None),  # 12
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
