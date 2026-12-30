"""Miniature camera lens, 7 elements, 4.075 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.95105, -0.020707, 0.030437, -0.08257, 0.10232, -0.068372, 0.021945, -0.00038735, -0.0013344, 0.00019333),
    2: (-30.341, -0.030095, -0.004956, 0.0094964, 0.0030084, -0.00060694, -0.0010253, -0.00022568, 0.00026692, 7.0046e-05),
    3: (-6.2572, -0.030864, 0.0061732, 0.018092, -0.030095, 0.020431, -0.0065534, -0.004617, 0.0042182, -0.00088246),
    4: (440.62, -0.044742, 0.08706, -0.16827, 0.12257, -0.045463, 0.010073, -0.0017067, -0.0001508, 9.679e-05),
    5: (-0.55901, -0.16682, 0.21676, -0.30824, 0.29055, -0.14522, 0.023281, 0.020742, -0.013158, 0.0020068),
    6: (0.67467, -0.17895, 0.20291, -0.3631, 0.46924, -0.36453, 0.14822, -0.022453, 0.0057047, -0.0034798),
    7: (-24.115, -0.040103, -0.0079404, -0.013258, 0.020939, -0.021819, 0.0039408, 0.0034624, 0.0021909, -0.00070501),
    8: (18.953, -0.0891, 0.066214, -0.074727, 0.031011, 0.015836, -0.015869, 0.0035176, -0.0003746, 0.00027996),
    9: (-0.57272, 0.072166, 0.0028772, -0.098714, 0.13075, -0.063969, 0.010921, 8.3844e-05, 0.0002224, -0.00012839),
    10: (-0.3254, 0.094731, -0.097645, 0.079236, -0.035082, 0.011564, -0.0020388, -3.4005e-05, -6.0498e-05, 3.0721e-05),
    11: (-10.372, 0.052863, -0.10185, 0.05877, -0.028506, 0.0068537, -0.00041187, -4.7539e-05, -2.0161e-05, 7.3488e-06),
    12: (-15.383, 0.046678, -0.043552, 0.0085816, -0.00049999, 2.0561e-05, -3.5813e-06, -3.4729e-07, -2.4815e-08, 1.1787e-08),
    13: (1.1623, -0.2088, 0.080471, -0.014923, 0.0013979, -3.8431e-05, -4.0631e-06, 2.9352e-07, 3.1999e-09, -5.0305e-10),
    14: (-0.66673, -0.18726, 0.079018, -0.027273, 0.0060998, -0.00083133, 6.5232e-05, -2.8101e-06, 7.7602e-08, -2.122e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.337, 0.411, 1.545),  # 1
    (4.207, 0.065, None),
    (3.284, 0.461, 1.456),
    (53.538, 0.051, None),
    (2.531, 0.2, 1.661),  # 5
    (1.843, 0.426, None),
    (24.551, 0.629, 1.545),
    (-6.527, 0.223, None),
    (-2.086, 0.215, 1.64),
    (-2.26, 0.073, None),  # 10
    (2.119, 0.446, 1.545),
    (2.343, 0.472, None),
    (4.976, 0.798, 1.5346),
    (1.787, 0.378, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.193, None),  # 16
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
