"""Camera lens, 8 elements, 4.68 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0692, 0.0023555, 0.0001169, -8.4e-05, 0.000694, -0.00186, 0.000844, 3.62e-05, -0.00028, 3.21e-05),
    2: (-99.0, -0.021921, 0.063546, -0.09883, 0.098506, -0.06655, 0.028728, -0.00838, 0.001932, -0.00032),
    3: (-99.0, -0.057573, 0.10311, -0.11708, 0.084318, 0.016019, -0.09967, 0.096328, -0.04202, 0.007197),
    4: (4.4544, -0.076695, 0.049447, 0.015037, -0.17507, 0.41343, -0.50574, 0.34232, -0.11304, 0.011858),
    5: (-42.0184, -0.045059, -0.058955, 0.062542, -0.00202, -0.27721, 0.64396, -0.6869, 0.36896, -0.08133),
    6: (23.9843, 0.16106, -0.86954, 0.96411, 0.7024, -3.2258, 4.1372, -2.7751, 0.98118, -0.14301),
    7: (45.8084, 0.1938, -0.74959, 0.23952, 2.6056, -6.0068, 6.6374, -4.1956, 1.4593, -0.21656),
    8: (62.6019, -0.23619, 0.85346, -2.2331, 3.7525, -4.1172, 2.9356, -1.3262, 0.34507, -0.03847),
    9: (-54.7095, -0.27497, 0.99765, -2.0927, 2.6505, -2.1417, 1.1228, -0.39467, 0.095156, -0.01292),
    10: (-42.013, -0.075114, 0.36968, -0.77497, 0.88641, -0.6, 0.23274, -0.04276, 0.000349, 0.000727),
    11: (-99.0, -0.037039, 0.060823, -0.26042, 0.42275, -0.42854, 0.26648, -0.0936, 0.014028, 0.0),
    12: (-26.0012, 0.071172, -0.16636, 0.15744, -0.1042, 0.04641, -0.01306, 0.002082, -0.00014, 0.0),
    13: (-1.2586, 0.085354, -0.19226, 0.18054, -0.11766, 0.049711, -0.01258, 0.001725, -9.9e-05, 0.0),
    14: (-99.0, 0.036664, -0.085386, 0.061173, -0.0282, 0.00809, -0.00135, 0.00012, -4.3e-06, 0.0),
    15: (-14.8657, -0.12752, 0.012634, 0.018708, -0.01067, 0.002857, -0.00043, 3.42e-05, -1.1e-06, 0.0),
    16: (-0.8006, -0.19632, 0.082797, -0.0294, 0.007661, -0.00133, 0.000142, -8.3e-06, 2.07e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8454, 0.7556, 1.55),  # 1
    (-1983.33, 0.0596, None),
    (8.9333, 0.242, 1.65),
    (3.0484, 0.4607, None),
    (37.4809, 0.4734, 1.55),  # 5
    (-5.9196, 0.0362, None),
    (-9.9409, 0.2, 1.55),
    (-19.0275, 0.0716, None),
    (-16.0, 0.2534, 1.66),
    (-15.0, 0.3006, None),  # 10
    (39.0602, 0.4384, 1.55),
    (7.0547, 0.1775, None),
    (11.9221, 0.6136, 1.65),
    (5.955, 0.1271, None),
    (2.5333, 0.5601, 1.54),  # 15
    (1.7699, 0.3385, None),
    (0.0, 0.1155, 1.52),
    (0.0, 0.3158, None),  # 18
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
