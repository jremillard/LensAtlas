"""Miniature camera lens, 6 elements, 1.19 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.059  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-53.9168, -0.15918, 0.28836, -2.7325, 14.854, -49.213, 101.6, -126.77, 87.412, -25.524),
    4: (2.6285, -0.35919, -0.34873, 30.268, -394.73, 2950.8, -13490.0, 37153.0, -56584.0, 36637.0),
    6: (-2.2285, -0.31217, 0.99, -4.4514, 31.538, -184.05, 695.57, -1570.8, 1932.2, -980.05),
    7: (-1.6176, 1.0597, -20.461, 190.97, -1131.2, 4482.6, -11857.0, 20110.0, -19786.0, 8609.8),
    8: (4.4255, 0.79566, -19.651, 179.36, -986.65, 3590.2, -8723.3, 13635.0, -12413.0, 5019.6),
    9: (-3.1549, -0.41116, 0.17073, 5.9658, -16.039, -31.252, 263.25, -619.33, 673.44, -288.23),
    10: (-7.1341, -0.65934, 4.3844, -27.657, 140.37, -486.85, 1108.0, -1568.7, 1245.4, -422.94),
    11: (31.7541, -0.77501, 2.0958, -1.8308, -15.266, 87.968, -224.61, 316.26, -233.42, 69.816),
    12: (-5.603, -0.25321, -0.74685, 2.5727, -3.7881, 2.8476, -0.33044, -1.3088, 1.0667, -0.28097),
    13: (-1.0955, -0.62951, 0.071374, 1.5324, -3.6715, 4.7435, -3.8026, 1.8719, -0.51646, 0.060864),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.5914, 0.45, 1.59),  # 1
    (0.94, 0.7035, None),
    (-8.0728, 1.0, 1.67),
    (-4.4553, 0.0327, None),
    (0.0, 0.1288, None),  # 5
    (1.1651, 0.5817, 1.55),
    (-0.9832, 0.03, None),
    (-2.3632, 0.22, 1.65),
    (1.1347, 0.0815, None),
    (1.7355, 0.5063, 1.55),  # 10
    (-5.0613, 0.3822, None),
    (0.9257, 0.358, 1.54),
    (0.8564, 0.5258, None),
    (0.0, 0.1526, 1.52),
    (0.0, 0.2555, None),  # 15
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
