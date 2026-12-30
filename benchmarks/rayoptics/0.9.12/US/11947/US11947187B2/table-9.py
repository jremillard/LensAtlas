"""Miniature camera lens, 8 elements, 9.08 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.45  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0591, 0.00011424, -0.00058071, 0.00046624, -9.8463e-05, -0.00010845, 8.6941e-05, -2.8313e-05, 4.5319e-06, -3.0211e-07),
    2: (6.0272, -0.010394, 0.02146, -0.021426, 0.012988, -0.0046485, 0.00096342, -0.00010941, 5.8852e-06, -1.0766e-07),
    3: (14.403, -0.0076108, 0.02595, -0.026028, 0.016797, -0.0067265, 0.001736, -0.00029904, 3.325e-05, -1.8091e-06),
    4: (1.4498, -0.0010995, 0.019119, -0.025821, 0.029306, -0.021972, 0.010915, -0.0033474, 0.0005663, -3.9976e-05),
    5: (15.522, -0.016198, 0.01062, -0.0074325, 0.0092545, -0.0070043, 0.0035174, -0.0010658, 0.00017137, -1.0923e-05),
    6: (11.2589, -0.014485, 0.0023234, 0.012764, -0.021734, 0.022068, -0.013365, 0.0048206, -0.00095705, 8.0861e-05),
    7: (50.0, -0.022999, 0.0002807, -0.010434, 0.016469, -0.014938, 0.0085334, -0.0029869, 0.00058192, -4.8711e-05),
    8: (23.0025, -0.037971, 0.032441, -0.053537, 0.053416, -0.035964, 0.015817, -0.0042359, 0.00061724, -3.7602e-05),
    9: (50.0, -0.049809, 0.033991, -0.034183, 0.025461, -0.014405, 0.0055498, -0.001244, 0.00012904, -3.325e-06),
    10: (50.0, -0.041705, 0.017321, -0.013106, 0.008335, -0.0042847, 0.0015766, -0.00037118, 4.8399e-05, -2.5979e-06),
    11: (50.0, -0.036826, -0.002651, 0.0070989, -0.0051495, 0.0018997, -0.00039399, 4.516e-05, -2.5618e-06, 5.605e-08),
    12: (-99.0, -0.034862, -0.0014737, 0.006364, -0.0038033, 0.0012351, -0.00023073, 2.4954e-05, -1.4657e-06, 3.6466e-08),
    13: (1.2144, -0.0037353, -0.02171, 0.007812, -0.0017039, 0.00024874, -2.3078e-05, 1.2966e-06, -4.0777e-08, 5.6471e-10),
    14: (24.1642, 0.017569, -0.025893, 0.0088713, -0.0019022, 0.00027927, -2.7179e-05, 1.6466e-06, -5.5693e-08, 7.9815e-10),
    15: (-1.2691, -0.011749, 0.0033845, -0.00027613, 4.1147e-06, 9.9663e-07, -9.0114e-08, 3.6024e-09, -7.1736e-11, 5.6769e-13),
    16: (-99.0, -0.025051, 0.0062313, -0.0010227, 0.00011216, -8.361e-06, 4.1911e-07, -1.3467e-08, 2.4815e-10, -1.9692e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.5748, 1.1956, 1.55),  # 1
    (12.2384, 0.05, None),
    (15.6034, 0.3, 1.68),
    (5.2672, 0.3144, None),
    (9.891, 0.3571, 1.55),  # 5
    (9.9342, 0.4753, None),
    (18.1521, 0.3311, 1.57),
    (12.5443, 0.1133, None),
    (29.8097, 0.3683, 1.68),
    (69.7972, 0.8072, None),  # 10
    (58.8988, 0.3567, 1.57),
    (-52.051, 0.8374, None),
    (7.2525, 0.35, 1.55),
    (20.1223, 0.9803, None),
    (-3.6928, 0.3, 1.54),  # 15
    (249.8212, 0.6102, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.9503, None),  # 18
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
