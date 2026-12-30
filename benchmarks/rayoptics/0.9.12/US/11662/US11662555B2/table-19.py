"""Miniature camera lens, 8 elements, 4.39 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0963, 0.00028528, 0.008705, -0.02623, 0.042286, -0.03836, 0.015553, 0.000651, -0.00284, 0.000657),
    2: (99.0, -0.00068325, -0.06512, 0.28558, -0.63496, 0.86875, -0.75778, 0.4079, -0.12333, 0.016011),
    3: (-93.5372, -0.024675, -0.06314, 0.32717, -0.70349, 0.96142, -0.84496, 0.45991, -0.13995, 0.018133),
    4: (4.0844, -0.064174, -0.0168, 0.10927, -0.19236, 0.18632, -0.02513, -0.12589, 0.1141, -0.03131),
    5: (-35.428, -0.0348, -0.08079, 0.000109, 0.31157, -1.0141, 1.7354, -1.6508, 0.82095, -0.16657),
    6: (23.9867, 0.14993, -0.52893, -0.99763, 5.9403, -11.14, 11.36, -6.747, 2.1961, -0.30138),
    7: (46.4346, 0.12836, -0.17244, -2.4925, 9.544, -16.393, 16.152, -9.4906, 3.127, -0.44773),
    8: (99.0, -0.16613, 0.70841, -2.5343, 5.5119, -7.5258, 6.4231, -3.3341, 0.96883, -0.12182),
    9: (-29.1592, -0.15985, 0.57863, -1.7839, 3.6861, -5.108, 4.5949, -2.5848, 0.83441, -0.11969),
    10: (81.782, -0.027733, 0.11606, -0.40812, 0.77575, -0.91651, 0.67915, -0.3045, 0.074597, -0.00742),
    11: (3.5433, 0.017215, -0.07652, -0.02483, 0.15287, -0.20802, 0.14214, -0.05115, 0.00753, 0.0),
    12: (-7.1315, 0.076508, -0.18366, 0.18399, -0.12796, 0.059166, -0.01744, 0.002961, -0.00022, 0.0),
    13: (-43.577, 0.07866, -0.18201, 0.16172, -0.10354, 0.042966, -0.0106, 0.001404, -7.7e-05, 0.0),
    14: (-71.3828, 0.041116, -0.07891, 0.051979, -0.02437, 0.007579, -0.00141, 0.000141, -5.7e-06, 0.0),
    15: (-9.9621, -0.17076, 0.062034, -0.01727, 0.005493, -0.0014, 0.000215, -1.7e-05, 5.52e-07, 0.0),
    16: (-0.8078, -0.21972, 0.103, -0.04225, 0.012455, -0.0024, 0.000283, -1.8e-05, 5.04e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8675, 0.75, 1.55),  # 1
    (167.59, 0.0296, None),
    (8.3971, 0.2342, 1.65),
    (3.0434, 0.3749, None),
    (30.4339, 0.3637, 1.55),  # 5
    (-5.895, 0.025, None),
    (-9.0794, 0.2027, 1.55),
    (-17.3228, 0.0943, None),
    (-9.3, 0.2304, 1.66),
    (-12.5, 0.2458, None),  # 10
    (9.2369, 0.4668, 1.55),
    (8.2651, 0.2091, None),
    (8.7254, 0.61, 1.65),
    (5.2533, 0.1534, None),
    (2.4287, 0.6083, 1.54),  # 15
    (1.608, 0.3507, None),
    (0.0, 0.1155, 1.52),
    (0.0, 0.328, None),  # 18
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
