"""Miniature camera lens, 7 elements, 3.98 mm, f/1.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0615, 0.002909, 0.005677, -0.00983, 0.017598, -0.01543, 0.007217, -0.00146, 0.0, 0.0),
    3: (-94.7017, -0.0191, 0.086256, -0.12836, 0.12043, -0.07205, 0.024953, -0.0038, 0.0, 0.0),
    4: (11.4534, -0.13577, 0.24483, -0.3198, 0.29056, -0.17189, 0.064246, -0.01231, 0.0, 0.0),
    5: (1.4754, -0.13345, 0.2086, -0.24874, 0.22894, -0.10687, 0.013799, 0.021254, 0.0, 0.0),
    6: (68.8007, -0.085941, 0.065282, -0.39949, 1.2936, -2.7981, 3.899, -3.3398, 1.6227, -0.34272),
    7: (88.5853, -0.11217, 0.013737, 0.013863, -0.40401, 1.359, -2.3454, 2.3215, -1.2329, 0.26989),
    8: (17.6141, -0.15899, -0.038693, 0.5271, -2.3499, 5.8866, -8.9276, 8.1798, -4.1688, 0.90913),
    9: (5.0041, -0.13263, 0.047609, -0.02704, -0.08787, 0.27016, -0.34856, 0.24642, -0.09393, 0.015313),
    10: (-99.0, -0.049077, 0.12362, -0.22393, 0.24556, -0.18621, 0.095474, -0.03159, 0.00605, -0.0005),
    11: (-1.3688, 0.033765, -0.033139, 0.036122, -0.03761, 0.029874, -0.01709, 0.006204, -0.00121, 9.61e-05),
    12: (-99.0, 0.10592, -0.25046, 0.19351, -0.09857, 0.036713, -0.01188, 0.003204, -0.00053, 3.52e-05),
    13: (95.7146, 0.17581, -0.33785, 0.27132, -0.14236, 0.051533, -0.0129, 0.002141, -0.00021, 9.11e-06),
    14: (-1.6413, -0.19181, 0.040481, 0.043609, -0.03427, 0.011919, -0.0024, 0.000288, -1.9e-05, 5.46e-07),
    15: (-7.4457, -0.15883, 0.087715, -0.02813, 0.005629, -0.00074, 6.72e-05, -4.7e-06, 2.77e-07, -9.5e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4966, None),  # 1
    (1.6867, 0.6457, 1.55),
    (23.0974, 0.1055, None),
    (5.0647, 0.21, 1.65),
    (2.1524, 0.349, None),  # 5
    (13.2168, 0.3359, 1.55),
    (-10.3615, 0.1977, None),
    (-4.8338, 0.3732, 1.65),
    (-8.8044, 0.4391, None),
    (500.0, 0.5805, 1.55),  # 10
    (-2.1725, 0.0257, None),
    (17.0419, 0.3716, 1.65),
    (55.4673, 0.3968, None),
    (-11.0043, 0.26, 1.55),
    (1.5538, 0.1951, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.4042, None),  # 17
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
