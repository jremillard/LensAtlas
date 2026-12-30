"""Miniature camera lens, 6 elements, 3.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    2: (0.0494, -0.041805, 1.1383, -12.735, 87.318, -372.12, 998.14, -1634.8, 1492.3, -580.83, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (5.1153, -0.078167, -0.36258, 2.3409, -8.9006, 4.2145, 109.0, -446.4, 739.39, -464.98, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-16.3995, -0.1319, 0.57588, -6.7328, 43.038, -152.33, 324.91, -445.87, 412.48, -215.93, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (89.9107, -0.0096597, -0.88562, 12.257, -103.99, 545.84, -1721.7, 3163.5, -3097.6, 1240.6, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-25.1023, -0.13932, -0.20221, 3.0941, -36.806, 208.94, -655.97, 1142.5, -1007.5, 339.94, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-48.3004, 0.0082556, -0.20361, 1.3141, -10.311, 44.778, -115.33, 177.58, -149.59, 52.665, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-90.0, -0.31947, 3.8472, -49.361, 412.06, -2298.1, 8794.8, -23393.0, 43150.0, -54093.0, 43940.0, -20850.0, 4386.0, 0.0, 0.0),
    9: (-0.0612, -0.092016, -2.339, 27.389, -191.04, 867.24, -2671.0, 5684.7, -8363.0, 8345.1, -5388.0, 2029.4, -338.4, 0.0, 0.0),
    10: (72.9948, -0.33087, 1.1081, -6.8121, 28.931, -88.122, 195.62, -315.46, 365.01, -295.68, 159.78, -51.684, 6.8687, 0.86297, -0.29134),
    11: (1.8209, -0.50479, 1.6851, -5.3566, 12.842, -22.423, 29.086, -28.235, 20.504, -11.074, 4.3843, -1.2358, 0.23453, -0.026787, 0.0013856),
    12: (-11.8074, -1.0327, 1.3286, -1.1207, 0.7502, -0.42489, 0.2017, -0.076458, 0.02214, -0.0047532, 0.00073796, -8.0223e-05, 5.7817e-06, -2.479e-07, 4.7839e-09),
    13: (-4.3304, -0.5151, 0.75305, -0.76511, 0.56525, -0.30753, 0.12383, -0.037013, 0.0082113, -0.001344, 0.00015992, -1.3438e-05, 7.5527e-07, -2.5454e-08, 3.8854e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.2178, None),  # 1
    (1.2847, 0.3706, 1.54),
    (2.6358, 0.1299, None),
    (-29.407, 0.1601, 1.67),
    (-64.7281, 0.0225, None),  # 5
    (4.5925, 0.21, 1.67),
    (3.2507, 0.1418, None),
    (-90.1906, 0.451, 1.54),
    (-3.079, 0.4441, None),
    (-18.3948, 0.3851, 1.6),  # 10
    (-3.6594, 0.3545, None),
    (1.296, 0.3359, 1.53),
    (0.6765, 0.3639, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4053, None),  # 15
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
