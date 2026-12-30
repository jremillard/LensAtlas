"""Zoom lens, 7 elements, 6 to 9 mm, f/2.2 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.3  # no value depends on it

POSITIONS = {  # d8, d14, d18, d20
    1: (1.6378, 1.6826, 0.8, 0.34724),
    2: (0.2, 0.9104, 3.0, 0.358425),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (-99.0, 0.01187846, -0.0026743, 0.00093406, -0.000116, -2.38e-06, 3.28e-06, -2.56e-07),
    5: (0.0, 0.01351841, -0.0049422, 0.00264485, -0.0005382, 3e-05, 5.95e-06, 7.55e-07),
    6: (0.0, -0.0436161, 8.15e-05, 0.00370749, -0.0015824, 0.000261, -2.84e-06, -1.89e-06),
    7: (0.0, -0.0830232, 0.01136849, -0.0042653, 0.00081745, -0.000163, 9.84e-07, -1.55e-12),
    9: (0.0, -0.0067639, -0.000987, 0.00037564, 0.00013021, -0.000154, 5.26e-05, -2.63e-07),
    10: (0.0, 0.00475946, 0.00525361, 0.00061199, -0.000287, -0.000227, 5.83e-05, 1.34e-07),
    11: (0.0, 0.02690547, 0.00438778, 0.00097024, -0.0017541, 0.000247, -2.91e-05, 2.14e-07),
    12: (-7.9787316, 0.01621541, 0.00307348, 0.00242223, -0.0011522, -0.000523, 0.000153, -8.72e-09),
    13: (0.0, -0.0124493, -0.0021431, 0.00231014, -0.0003794, -7.53e-06, 5.76e-06, -2.78e-07),
    14: (0.0, 3.52e-05, -0.00821, 0.000819, 0.00107, -0.00027, 4.21e-05, -2.27e-07),
    15: (0.0, 0.0298, -0.0189, 0.00513, -0.000264, -0.000232, 2e-07, -1.16e-13),
    16: (0.0, 0.0358, -0.0203, 0.00755, -0.000723, -0.000145, 2.18e-05, 2.27e-08),
    17: (0.0, -0.102, 0.0152, 0.00409, -0.00155, 0.000144, 0.0, 0.0),
    18: (0.0, -0.144, 0.0479, -0.0116, 0.00154, -8.97e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d14, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.32, 1.6349),  # 1
        (0.0, 2.32, 1.6349),
        (0.0, 0.7, None),
        (800.25, 0.8312, 1.6349),
        (-18.64867, 0.25, None),  # 5
        (4.110698, 0.8, 1.5311),
        (1.91775, 0.3725, None),
        (0.0, d8, None),
        (2.40281, 1.0, 1.5311),
        (-5.54501, 0.1958, None),  # 10
        (-3.570563, 0.7043, 1.66),
        (-8.791745, 0.12, None),
        (15.54871, 0.5283, 1.5311),
        (-10.30075, d14, None),
        (-3.953767, 1.2805, 1.66),  # 15
        (-3.767758, 0.4127, None),
        (11.06313, 0.5, 1.5311),
        (2.442708, d18, None),
        (0.0, 0.21, 1.5167),
        (0.0, d20, None),  # 20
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
