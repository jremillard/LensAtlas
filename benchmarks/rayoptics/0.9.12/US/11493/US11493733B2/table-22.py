"""Miniature camera lens, 8 elements, 3.87 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.2464, -0.01198, -0.01476, 0.028183, -0.07512, 0.097643, -0.07654, 0.034919, -0.00858, 0.000888),
    2: (-99.0, -0.05274, -0.02429, 0.19797, -0.38389, 0.41432, -0.28115, 0.11887, -0.02862, 0.002999),
    4: (71.9946, -0.05547, -0.11868, 0.57072, -0.99241, 1.1921, -1.2657, 1.1346, -0.63897, 0.15545),
    5: (-14.1134, 0.086632, -0.6281, 1.0042, 0.29978, -3.3394, 5.1248, -3.5581, 1.072, -0.06238),
    6: (-13.5273, 0.1261, -0.46525, -0.07617, 3.4238, -9.7096, 14.506, -12.883, 6.5855, -1.5273),
    7: (-2.9097, 0.000544, -0.0121, -0.24362, 0.96408, -2.4327, 4.5451, -5.8477, 4.44, -1.4343),
    8: (64.1005, -0.10644, 0.077428, -0.70658, 3.0268, -8.635, 15.642, -17.48, 11.048, -2.9831),
    9: (74.762, -0.17266, -0.04463, -0.01288, 0.26793, -0.83078, 1.4743, -1.4809, 0.79005, -0.1723),
    10: (-99.0, -0.21367, 0.036769, -0.12672, -0.38508, 2.2937, -4.7874, 5.2884, -3.0566, 0.71788),
    11: (30.1546, -0.18247, 0.22615, -0.41357, 0.38471, 0.065496, -0.68385, 0.7905, -0.40035, 0.078953),
    12: (99.0, -0.20609, 0.17399, 0.35454, -1.5327, 2.5809, -2.4951, 1.386, -0.40358, 0.047257),
    13: (-71.6921, -0.16814, -0.14308, 1.0248, -2.399, 3.2304, -2.6744, 1.3283, -0.36005, 0.04078),
    14: (2.5438, 0.031732, -0.36731, 0.88137, -1.4662, 1.608, -1.1518, 0.51316, -0.12899, 0.014042),
    15: (-22.1978, -0.05727, 0.1574, -0.32054, 0.39068, -0.28926, 0.13066, -0.0352, 0.005203, -0.00033),
    16: (-1.0892, -0.23924, 0.15703, -0.08521, 0.060241, -0.02966, 0.008513, -0.0014, 0.000122, -4.4e-06),
    17: (-12.4495, -0.14729, 0.10743, -0.05696, 0.021819, -0.00599, 0.001123, -0.00014, 9.42e-06, -2.9e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.1023, 0.6764, 1.55),  # 1
    (-3585.2, 0.0675, None),
    (0.0, 0.04, None),
    (16.334, 0.23, 1.67),
    (5.6741, 0.0458, None),  # 5
    (4.6286, 0.23, 1.67),
    (3.4244, 0.207, None),
    (8.628, 0.4787, 1.55),
    (-9.4915, 0.131, None),
    (18.0619, 0.2303, 1.67),  # 10
    (10.1855, 0.1739, None),
    (34.208, 0.23, 1.67),
    (24.4607, 0.1557, None),
    (9.8562, 0.4816, 1.55),
    (-2.1161, 0.438, None),  # 15
    (-3.1275, 0.23, 1.54),
    (1.6793, 0.2207, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.4735, None),  # 19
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
