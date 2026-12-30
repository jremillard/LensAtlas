"""Wide-angle lens, 7 elements, 2.916 mm, f/1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (69.587, 0.0055075, -0.00077786, 0.00011346, -1.2665e-05, 9.7843e-07, -5.0305e-08, 1.6452e-09, -3.1071e-11, 2.6863e-13),
    5: (0.477, 0.0064604, 0.00023257, -0.00067096, 0.00033178, -8.742e-05, 1.3819e-05, -1.3135e-06, 6.9229e-08, -1.5634e-09),
    6: (36.729, -0.0018252, -0.00058479, 0.00027868, -9.3369e-05, 1.8444e-05, -2.2272e-06, 1.5576e-07, -5.452e-09, 6.797e-11),
    7: (-12.349, -0.0047317, 0.0003474, 3.1195e-05, -3.4952e-05, 1.2529e-05, -2.5472e-06, 3.0147e-07, -1.9266e-08, 5.2017e-10),
    10: (-96.435, -0.0016126, 0.00029507, -0.00040637, 0.00021814, -6.7502e-05, 1.2813e-05, -1.4642e-06, 9.24e-08, -2.4694e-09),
    11: (-31.845, -0.014734, 0.0040625, -0.00049221, -0.00020008, 9.008e-05, -1.7209e-05, 1.8146e-06, -1.02e-07, 2.3514e-09),
    12: (-31.845, -0.014734, 0.0040625, -0.00049221, -0.00020008, 9.008e-05, -1.7209e-05, 1.8146e-06, -1.02e-07, 2.3514e-09),
    13: (-6.888, -0.0057877, 0.0021055, -0.00059139, 0.00010582, -1.3012e-05, 1.0689e-06, -5.5038e-08, 1.6206e-09, -2.2772e-11),
    14: (-3.2344, -0.0045682, 0.0012707, -0.00023757, 3.3366e-05, -3.4413e-06, 2.4782e-07, -1.1744e-08, 3.2449e-10, -3.8463e-12),
    15: (-178.77, -0.0064457, 0.0016399, -0.00030033, 4.2229e-05, -4.1116e-06, 2.6779e-07, -1.1194e-08, 2.7027e-10, -2.811e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -12.861, None),  # 1
    (18.14, 1.545, 1.7725),
    (4.664, 2.296, None),
    (40.294, 0.713, 1.5365),
    (4.48, 2.202, None),  # 5
    (-21.772, 4.972, 1.6604),
    (-7.915, 1.061, None),
    (13.11, 1.734, 1.497),
    (-5.729, 0.177, None),
    (16.646, 2.316, 1.5365),  # 10
    (-7.617, 0.0, None),
    (-7.617, 0.777, 1.6604),
    (5.326, 0.862, None),
    (4.822, 3.618, 1.5365),
    (-14.113, 0.359, None),  # 15
    (0.0, 0.9, 1.5168),
    (0.0, 2.832, None),  # 17
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
print(json.dumps(out))
