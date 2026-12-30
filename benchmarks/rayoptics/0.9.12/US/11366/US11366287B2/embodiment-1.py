"""Miniature camera lens, 6 elements, 4.84 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.25361, 0.0011442, 0.028561, -0.05941, 0.07626, -0.054538, 0.020722, -0.0033627, 0.0, 0.0),
    2: (-2.0945, -0.07885, 0.072959, -0.063722, 0.063909, -0.051475, 0.022564, -0.0040207, 0.0, 0.0),
    3: (12.0, -0.10959, 0.081004, 0.0060573, -0.034191, 0.010801, 0.0044222, -0.0018597, 0.0, 0.0),
    4: (9.8761, -0.052966, 0.020387, 0.1421, -0.30856, 0.33053, -0.18638, 0.045622, 0.0, 0.0),
    5: (-10.0, -0.11773, 0.16709, -0.32245, 0.29045, -0.10242, -0.022528, 0.018527, 0.0, 0.0),
    6: (-7.0341, -0.59086, 1.3567, -2.3451, 2.6282, -1.9591, 0.94346, -0.26594, 0.033315, 0.0),
    7: (-11.225, -0.58931, 1.0391, -1.2914, 0.99891, -0.45828, 0.11537, -0.012529, 0.0, 0.0),
    8: (-22.128, -0.26845, 0.27517, -0.17611, 0.073571, -0.017036, 0.0012619, 0.00021187, -3.367e-05, 0.0),
    9: (10.0, -0.058935, 0.056076, -0.022722, -0.0032061, 0.0060822, -0.0022948, 0.00042565, -4.0515e-05, 1.5907e-06),
    10: (-1.9632, 0.039555, -0.019323, 0.016034, -0.0094091, 0.0035036, -0.00082048, 0.00011653, -9.1677e-06, 3.0652e-07),
    11: (2.0536, -0.11508, 0.065467, -0.032517, 0.011882, -0.0026815, 0.00036751, -3.003e-05, 1.3497e-06, -2.5723e-08),
    12: (-12.952, -0.050722, 0.015174, -0.0033252, 0.00022941, 7.7607e-05, -2.3066e-05, 2.6849e-06, -1.4905e-07, 3.2393e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.83, 0.849, 1.5444),  # 1
    (5.985, 0.083, None),
    (6.526, 0.265, 1.67),
    (4.249, 0.55, None),
    (50.133, 0.366, 1.6153),  # 5
    (2.528, 0.06, None),
    (2.061, 0.3, 1.6153),
    (4.252, 0.219, None),
    (17.296, 0.954, 1.5444),
    (-2.046, 0.648, None),  # 10
    (-6.837, 0.392, 1.5438),
    (2.136, 0.34, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.513, None),  # 14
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
