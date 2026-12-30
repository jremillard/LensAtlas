"""Wide-angle lens, 6 elements, 2.746 mm, f/1.852. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 5
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-48.6416, 0.10704, -0.073052, 0.03916, -0.016609, 0.0048604, -0.0012702, 1.2305e-05, -9.5044e-05, -7.6631e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-180.45, 0.36038, -0.38662, 0.43756, -0.44137, 0.29104, -0.086462, -0.047544, -0.0037313, -0.064145, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-1.68221, 0.05992, -0.1173, 0.038141, 0.18849, -0.43853, 0.49037, -0.29076, 0.10263, 0.0019845, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (2.52336, 0.040193, -0.79229, 9.7768, -72.432, 343.95, -1081.2, 2275.9, -3172.5, 2808.0, -1428.0, 317.39, 0.0, 0.0, 0.0),
    5: (0.644577, 0.012827, 0.13506, -1.3295, 10.087, -56.747, 212.9, -453.6, 246.78, 1227.1, -3236.5, 3280.1, -1256.1, 0.0, 0.0),
    6: (0.717356, -0.15181, -0.24433, 5.5007, -54.228, 367.04, -1780.7, 6232.4, -15757.0, 28665.0, -37049.0, 33119.0, -19435.0, 6727.3, -1040.1),
    7: (24.3453, -0.36171, 1.3618, -17.55, 153.91, -890.41, 3558.0, -10102.0, 20670.0, -30552.0, 32303.0, -23808.0, 11610.0, -3365.2, 439.29),
    8: (0.625164, -0.16744, 0.087352, -1.4563, 11.393, -46.387, 120.25, -213.29, 266.97, -238.3, 150.86, -66.196, 19.141, -3.2813, 0.25238),
    9: (8.20504, 0.052525, 0.22033, -3.5237, 19.487, -63.909, 139.68, -213.28, 232.51, -182.15, 101.79, -39.595, 10.187, -1.558, 0.10727),
    10: (-1.17763, 0.2717, -0.50137, 1.2359, -3.0521, 5.867, -8.1331, 8.0702, -5.7499, 2.9368, -1.0624, 0.26467, -0.042965, 0.004064, -0.00016835),
    11: (-1.02145, -0.21072, 0.24152, -0.27588, 0.22948, -0.13141, 0.04995, -0.01123, 0.00063869, 0.00047395, -0.00017795, 3.2219e-05, -3.4059e-06, 2.0147e-07, -5.1798e-09),
    12: (-4.36755, -0.059507, 0.066727, -0.077566, 0.064413, -0.037641, 0.01576, -0.0047951, 0.0010667, -0.00017312, 2.0238e-05, -1.6575e-06, 9.0189e-08, -2.9266e-09, 4.2851e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.245, 0.429, 1.5444),  # 1
    (11.317, 0.214, None),
    (2.34, 0.521, 1.6153),
    (3.094, 0.052, None),
    (3.027, 0.823, 1.5444),  # 5
    (-3.666, 0.212, None),
    (5.522, 0.429, 1.67),
    (2.96, 0.218, None),
    (-6.495, 1.333, 1.5444),
    (-0.928, 0.02, None),  # 10
    (1.875, 0.525, 1.64),
    (0.783, 0.853, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.617, None),  # 14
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
