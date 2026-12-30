"""Miniature camera lens, 6 elements, 4.165 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.47047, -0.016471442, 0.00728881, -0.011796018, 0.012941522, -0.010074209, 0.003081325, -0.000357796),
    2: (0.23638, -0.031006922, -0.001842867, 0.007230357, -0.002649362, -0.013968306, 0.007964928, -0.001529179),
    3: (-7.246, 0.003724244, -0.043462758, 0.003453493, 0.035522641, -0.07346145, 0.032779637, -0.002655984),
    4: (11.56, -0.050592522, -0.034780226, -0.037676256, 0.059149079, -0.067448323, 0.027661419, -0.001365027),
    5: (-165830.0, -0.082160918, -0.038701081, -0.063030232, -0.008141922, 0.027972529, 0.003870432, -0.002045385),
    6: (37506.0, -0.052311871, 0.038330167, -0.14116746, 0.15286997, -0.087043087, 0.021048724, -7.69773e-05),
    7: (3.2064, -0.044884782, 0.055972554, 0.077571934, -0.056248069, -0.012117905, 0.020429892, -0.004513464),
    8: (-0.32798, 0.013053393, -0.035117881, 0.061538955, -0.036875821, 0.017947332, -0.002980526, -7.37826e-05),
    9: (-8.8724, 0.017537761, -0.20092155, 0.36185248, -0.43049886, 0.30193681, -0.11163354, 0.016787003),
    10: (-0.8543, -0.1641236, 0.23673514, -0.25760283, 0.17142179, -0.063713951, 0.0124, -0.00099),
    11: (-11.751, -0.1641236, 0.031249738, -0.002283517, -0.000273392, 1.43e-05, 7.67e-06, -7.16e-07),
    12: (-4.1701, -0.10563077, 0.016468626, -0.002975045, 0.000318783, -1.76e-05, 4.09e-07, -4.55e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.84, 0.371, 1.6791),  # 1
    (2.253, 0.173, None),
    (2.549, 0.427, 1.514),
    (5.594, 0.343, None),
    (282.34, 0.218, 1.7293),  # 5
    (282.248, 0.252, None),
    (-2.82, 0.527, 1.7001),
    (-1.514, 0.054, None),
    (-1.725, 0.246, 1.614),
    (-9.375, 0.223, None),  # 10
    (1.606, 1.058, 1.5015),
    (1.877, 0.704, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.683, None),  # 14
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
