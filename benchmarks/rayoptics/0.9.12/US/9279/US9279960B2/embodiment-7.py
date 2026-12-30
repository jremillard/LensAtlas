"""Miniature camera lens, 6 elements, 4.06 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.89393, -0.018268, -0.019705, 0.022302, -0.062155, 0.057357, -0.027041, 0.0),
    3: (-1.0, 0.0057053, 0.010203, -0.00019756, -0.054348, 0.059614, -0.024544, 0.0),
    4: (-1.0, -0.051438, 0.080476, -0.012866, -0.086134, 0.10167, -0.034813, 0.0),
    5: (-2.889, -0.00065785, 0.068381, 0.023556, -0.081402, 0.073324, -0.0069998, 0.0),
    6: (-20.0, -0.084019, -0.097969, 0.17443, -0.24446, 0.17211, -0.04713, 0.0029534),
    7: (-1.0, -0.049547, -0.11128, 0.17026, -0.14271, 0.059724, -0.0044581, -0.0019302),
    8: (-0.88724, -0.071687, 0.071146, -0.017992, 0.0033787, -0.00050036, -0.00010062, 0.0),
    9: (2.1241, -0.10798, 0.093176, -0.07822, 0.055664, -0.020247, 0.0034519, -0.00023267),
    10: (-20.0, 0.11496, -0.13373, 0.074071, -0.027691, 0.0058036, -0.00049026, 0.0),
    11: (-20.0, 0.075613, -0.05486, 0.014959, -0.0024684, 0.00019158, 3.9092e-06, -1.2026e-06),
    12: (-3.5627, -0.071326, -0.0053845, 0.008328, -0.0019624, 0.00021666, -1.1666e-05, 2.3936e-07),
    13: (-1.351, -0.12444, 0.036582, -0.0095893, 0.0019037, -0.00023369, 1.5347e-05, -4.1236e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.284, None),  # 1
    (1.69, 0.616, 1.57),
    (20.184, 0.053, None),
    (3.124, 0.18, 1.66),
    (1.86, 0.692, None),  # 5
    (-63.505, 0.299, 1.66),
    (28.945, 0.211, None),
    (-3.533, 0.401, 1.57),
    (-4.28, 0.05, None),
    (19.499, 0.752, 1.57),  # 10
    (-88.302, 0.05, None),
    (1.557, 0.8, 1.57),
    (1.451, 0.6, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.289, None),  # 15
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
print(json.dumps(out))
