"""Miniature camera lens, 7 elements, 4.4 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0346, -0.0036432, 0.0016617, -0.0011437, -0.00067958, -0.00036187, -0.00010417, 4.442e-05, -1.0514e-05, -1.0299e-05),
    2: (4.3699, -0.11942, 0.019966, -0.0043695, 0.00088737, 0.00036911, 0.0003664, 5.7551e-05, 9.2066e-05, 8.822e-06),
    3: (-99.0, 0.025497, -0.0058487, 0.0070932, 0.0014913, 0.0015187, 0.00071087, 0.00010388, 0.00017432, -2.4938e-05),
    4: (99.0, 0.033536, -0.028858, 0.01264, -0.0023723, 0.0017438, 0.00010412, 0.00019686, 0.00012254, 1.623e-05),
    5: (0.1823, -0.46749, 0.013878, 0.0019002, -0.003741, 0.00084325, -0.00013425, -6.5788e-05, 2.6861e-05, -1.4795e-05),
    6: (-0.0078, -0.3608, 0.021769, -0.0013694, -0.0001506, 0.00040063, 0.00026041, -5.7976e-05, 4.626e-05, -1.234e-05),
    7: (-86.1824, -0.010327, -0.033671, -0.0023369, 0.00040437, 0.0009366, 0.00043893, 0.0001904, 6.0867e-05, 5.8336e-06),
    8: (7.044, -0.12916, -0.029777, -0.011245, 0.0012291, -0.00036856, -0.00024348, 3.2303e-05, -5.7901e-05, 2.9671e-05),
    9: (0.0072, -0.58336, 0.053199, 0.00098211, 0.0044156, 0.00016736, -0.0011512, 1.0974e-05, -1.7454e-05, 5.6485e-05),
    10: (0.2087, -0.60159, 0.049489, 0.0047736, 0.00076435, 0.0015277, -0.0011571, 0.00016416, -0.00011972, 2.4278e-05),
    11: (17.6929, 0.1845, 0.0088602, 0.0066442, -0.0063829, 0.0013779, 0.00041042, -2.4906e-05, 2.5396e-05, 2.6208e-05),
    12: (-1.4435, 0.31648, 0.05047, 0.0037006, -0.014709, -0.0016962, 0.0011827, 0.00064141, -0.00010941, -1.4367e-05),
    13: (3.8571, -0.72112, 0.16856, 0.00084916, 0.0033774, -0.0027328, -0.0028561, -0.00089863, -7.6517e-05, 6.3823e-06),
    14: (-3.731, -1.9577, 0.20146, -0.085481, 0.037877, -0.0094701, 0.0016591, -0.0015032, 0.00053495, 4.8759e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.4179, 0.6926, 1.55),  # 1
    (7.7422, 0.0776, None),
    (26.5, 0.2218, 1.67),
    (35.0, 0.025, None),
    (2.0415, 0.2, 1.66),  # 5
    (1.6342, 0.5618, None),
    (-14.4989, 0.5175, 1.55),
    (-5.3798, 0.025, None),
    (2.68, 0.2413, 1.67),
    (2.75, 0.4164, None),  # 10
    (-9.1738, 0.8373, 1.55),
    (-1.89, 0.7752, None),
    (-5.676, 0.55, 1.55),
    (2.4323, 0.5507, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.1864, None),  # 16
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
