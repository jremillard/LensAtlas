"""Camera lens, 8 elements, 3.95 mm, f/1.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0956, -0.00878, -0.00041, -0.01852, 0.03576, -0.05223, 0.044359, -0.02228, 0.005453, -0.00046),
    2: (-11.0929, -0.06952, 0.000352, 0.1444, -0.28157, 0.29909, -0.21193, 0.10034, -0.0289, 0.003813),
    3: (-7.9735, -0.07156, -0.0524, 0.2203, 0.23079, -1.6922, 3.2128, -3.2022, 1.7201, -0.39146),
    4: (-0.6578, 0.12647, -0.63588, 0.68617, 2.017, -9.362, 18.107, -19.851, 11.998, -3.0527),
    5: (-11.7402, 0.16329, -0.65931, 0.69239, 1.2342, -6.2992, 12.678, -14.843, 9.8272, -2.7892),
    6: (-3.2645, 0.007532, -0.0788, -0.22407, 2.0425, -7.3765, 15.633, -19.75, 13.666, -3.93),
    7: (67.6218, -0.08543, 0.090485, -1.1515, 5.4765, -16.458, 30.955, -35.423, 22.474, -5.9752),
    8: (58.9919, -0.13645, -0.00627, -0.05825, -0.42556, 1.7819, -3.2365, 3.3402, -1.8995, 0.47013),
    9: (-99.0, -0.20911, 0.12208, -0.12399, -0.64782, 2.264, -3.4882, 2.9632, -1.31, 0.21323),
    10: (40.1345, -0.19488, 0.122, 0.29174, -1.5322, 3.1168, -3.6279, 2.4733, -0.92486, 0.14763),
    11: (-99.0, -0.13331, -0.15754, 1.1851, -3.0244, 4.3842, -3.8665, 2.0151, -0.56402, 0.065018),
    12: (1.2087, -0.10292, -0.36002, 1.4172, -2.7378, 3.19, -2.3315, 1.0446, -0.2608, 0.027657),
    13: (33.1875, -0.00395, -0.37505, 0.90541, -1.2989, 1.1596, -0.66754, 0.24059, -0.04939, 0.004461),
    14: (-9.8945, 0.020892, -0.09318, 0.11467, -0.06426, 0.007393, 0.009876, -0.00523, 0.001038, -7.6e-05),
    15: (-1.0356, -0.25815, 0.23589, -0.18491, 0.12401, -0.05379, 0.014225, -0.00225, 0.000196, -7.4e-06),
    16: (-12.57, -0.14353, 0.1146, -0.07114, 0.031477, -0.00971, 0.002013, -0.00027, 2.02e-05, -6.7e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8255, 0.6708, 1.55),  # 1
    (10.8819, 0.119, None),
    (7.1848, 0.23, 1.67),
    (6.2945, 0.04, None),
    (5.5664, 0.23, 1.67),  # 5
    (3.1164, 0.2039, None),
    (8.7232, 0.4317, 1.55),
    (-9.9208, 0.1367, None),
    (-1245.08, 0.2527, 1.67),
    (9.4497, 0.1471, None),  # 10
    (-41.4692, 0.3003, 1.67),
    (-39.3965, 0.1314, None),
    (11.0956, 0.502, 1.55),
    (-1.8839, 0.3301, None),
    (-3.4589, 0.2965, 1.54),  # 15
    (1.5919, 0.2375, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.4903, None),  # 18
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
