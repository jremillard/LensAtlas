"""Miniature camera lens, 6 elements, 5.99 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0564, -0.00789, -0.00939, 0.022714, -0.08074, 0.15731, -0.1854, 0.12786, -0.04805, 0.007688),
    2: (1.6167, 0.04085, -0.05226, 0.22297, -0.55308, 0.75609, -0.62332, 0.32248, -0.10028, 0.014875),
    3: (-99.0, 0.040257, -0.00186, 0.16968, -0.45423, 0.42654, -0.03581, -0.20727, 0.13563, -0.02693),
    4: (6.0361, 0.017871, 0.12372, -0.39922, 1.6645, -4.6298, 7.5827, -7.1526, 3.5979, -0.75197),
    5: (99.0, 0.080248, -0.02408, 1.0651, -5.0884, 14.299, -24.911, 26.657, -15.982, 4.1252),
    6: (3.648, 0.026427, -0.01295, 0.43982, -1.5877, 2.8924, -2.4251, 0.020637, 1.5711, -0.81328),
    7: (-16.0656, -0.19911, -0.33891, 1.4257, -5.9431, 14.2, -21.758, 19.862, -9.9666, 2.234),
    8: (0.006, -0.16327, -0.06652, -0.33278, 1.1004, -0.40662, -2.1895, 3.5682, -2.2026, 0.50635),
    9: (3.5589, 0.010836, -0.07812, -0.61719, 3.0383, -5.0823, 4.0846, -1.4796, 0.077786, 0.058527),
    10: (-34.4829, 0.057407, -0.1348, 0.41236, -0.60217, 0.50046, -0.25642, 0.080323, -0.0141, 0.00106),
    11: (-6.0287, -0.06173, 0.035997, -0.02408, 0.010972, -0.00307, 0.000842, -0.00024, 3.98e-05, -2.7e-06),
    12: (67.311, -0.09869, 0.054252, -0.03305, 0.014718, -0.00469, 0.000951, -0.0001, 2.48e-06, 2.93e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5791, 0.861, 1.55),  # 1
    (-8.8843, 0.05, None),
    (-283.895, 0.2392, 1.67),
    (4.1435, 0.4086, None),
    (20.9973, 0.2506, 1.55),  # 5
    (6.1315, 0.4946, None),
    (-5.3482, 0.5082, 1.65),
    (-5.5663, 0.0863, None),
    (-2.7484, 0.2, 1.55),
    (-5.8179, 0.8946, None),  # 10
    (-3.6252, 0.7934, 1.55),
    (-17.511, 0.1853, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3295, None),  # 14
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
