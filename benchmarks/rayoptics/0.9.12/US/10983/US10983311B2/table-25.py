"""Miniature camera lens, 7 elements, 4.06 mm, f/1.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.1976, -0.01512, 0.013686, -0.10703, 0.23267, -0.30878, 0.25718, -0.1277, 0.034442, -0.00391),
    3: (0.7215, 0.060324, -0.24777, 0.12025, 0.38023, -0.78079, 0.74845, -0.41428, 0.12632, -0.01666),
    4: (0.5626, 0.088799, -0.19008, -0.11327, 1.069, -2.0793, 2.2983, -1.5444, 0.58362, -0.09524),
    5: (15.9991, -0.01363, -0.04406, 0.11708, -0.2249, 0.44271, -0.66543, 0.61925, -0.3097, 0.06218),
    6: (-5.5656, -0.06723, -0.01582, 0.23108, -0.63781, 1.4035, -2.0825, 1.8628, -0.9029, 0.18018),
    7: (-0.5543, -0.06517, 0.036386, 0.057067, -0.18935, 0.53844, -0.92843, 0.91028, -0.46194, 0.094292),
    8: (-96.7229, -0.04264, 0.087273, -0.56894, 1.8386, -3.8604, 5.1711, -4.2393, 1.9326, -0.36966),
    9: (-74.1882, -0.06502, -0.17554, 0.75034, -1.8149, 2.5205, -2.1726, 1.1864, -0.38672, 0.058915),
    10: (-99.0, -0.19856, 0.22223, -0.87732, 2.739, -5.1936, 5.7633, -3.6905, 1.27, -0.18337),
    11: (73.8801, -0.1854, 0.15565, -0.43045, 1.0234, -1.4615, 1.2254, -0.59434, 0.15477, -0.01676),
    12: (99.0, -0.0173, -0.14841, 0.15677, -0.07606, 0.003719, 0.006385, 0.001426, -0.00153, 0.00023),
    13: (-6.35, -0.02448, -0.08433, 0.11203, -0.08726, 0.051335, -0.01972, 0.004453, -0.00054, 2.65e-05),
    14: (-1.205, -0.14122, 0.026886, 0.021554, -0.0088, 0.000495, 0.000345, -8.7e-05, 8.53e-06, -3.2e-07),
    15: (-9.8114, -0.1405, 0.10447, -0.06335, 0.027588, -0.00829, 0.001656, -0.00021, 1.49e-05, -4.6e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.3873, None),  # 1
    (1.9538, 0.3949, 1.55),
    (2.8006, 0.03, None),
    (2.4922, 0.6438, 1.55),
    (16.6762, 0.0037, None),  # 5
    (2.8971, 0.22, 1.67),
    (1.9349, 0.3228, None),
    (78.7675, 0.4556, 1.55),
    (-11.8606, 0.1529, None),
    (-200.0, 0.3, 1.67),  # 10
    (16.5207, 0.2439, None),
    (-35.4471, 0.6345, 1.55),
    (-1.363, 0.3058, None),
    (-3.7374, 0.3, 1.54),
    (1.5167, 0.2921, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.4791, None),  # 17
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
