"""Miniature camera lens, 6 elements, 3.87 mm, f/1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.5787, 0.061804, 0.0034033, -0.034696, 0.05895, -0.06009, 0.030669, -0.0072163),
    2: (-37.6742, -0.10144, 0.10806, 0.014464, -0.2029, 0.24999, -0.14087, 0.030573),
    3: (-25.1493, -0.16119, 0.25986, 0.027605, -0.37524, 0.43038, -0.20243, 0.032002),
    4: (-16.8512, 0.031557, 0.057324, 0.2753, -0.62792, 0.71338, -0.41032, 0.13174),
    5: (-80.0, -0.11395, -0.16726, 0.8015, -2.1428, 3.2208, -2.5841, 0.88092),
    6: (79.1813, -0.098597, -0.061531, 0.11663, -0.2056, 0.21471, -0.11364, 0.025674),
    7: (-80.0, 0.023282, 0.016671, -0.048096, 0.006113, 0.012506, -0.0080734, 0.0016092),
    8: (-13.8203, -0.057454, 0.11753, -0.12888, 0.089872, -0.037302, 0.0079728, -0.00067447),
    9: (-44.6756, 0.12721, -0.2851, 0.14365, -0.014727, -0.0096776, 0.0033687, -0.00032997),
    10: (-25.7191, 0.24459, -0.46426, 0.32676, -0.12764, 0.029345, -0.0036789, 0.00019267),
    11: (-23.7817, -0.21334, 0.018068, 0.064621, -0.034958, 0.0081245, -0.00091807, 4.1233e-05),
    12: (-6.408, -0.20793, 0.1417, -0.058523, 0.014868, -0.0023286, 0.00020683, -7.9281e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6785, 0.71, 1.62),  # 1
    (5.2021, 0.0967, None),
    (3.8462, 0.24, 1.67),
    (2.4759, 0.4024, None),
    (96.5645, 0.5682, 1.55),  # 5
    (34.1251, 0.3825, None),
    (34.1771, 0.4972, 1.55),
    (-1.9214, 0.0312, None),
    (-26.4056, 0.35, 1.65),
    (-13.7458, 0.0914, None),  # 10
    (7.219, 0.33, 1.54),
    (1.2358, 0.5033, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3371, None),  # 14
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
