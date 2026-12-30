"""Miniature camera lens, 6 elements, 6.662 mm, f/2.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.35211, 0.0031943, 0.00028415, 0.00074875, -0.0014831, 0.0016524, -0.0010823, 0.00041896, -8.9726e-05, 8.2053e-06),
    2: (-52.178, -0.014086, 0.073153, -0.14009, 0.18, -0.16161, 0.098715, -0.038914, 0.0089102, -0.00089863),
    3: (91.614, -0.04721, 0.13831, -0.23246, 0.28377, -0.25252, 0.15708, -0.064448, 0.015733, -0.0017346),
    4: (-9.872, 0.0027031, 0.080643, -0.10996, 0.10728, -0.070346, 0.028735, -0.0073276, 0.0018235, -0.00038765),
    5: (-99.0, 0.049621, 0.0082344, -0.027699, 0.019104, -0.009305, -0.010789, 0.018866, -0.011191, 0.0024298),
    6: (99.0, 0.028345, 0.013174, -0.040831, 0.01327, 0.0014343, -0.024333, 0.025502, -0.0097835, 0.0013327),
    7: (2.0396, -0.17379, 0.03938, 0.052202, -0.42267, 0.97689, -1.2556, 0.92308, -0.353, 0.054207),
    8: (-63.84, -0.05255, -0.10318, 0.25849, -0.48695, 0.64836, -0.56339, 0.30561, -0.09045, 0.010909),
    9: (4.0972, -0.040986, 0.047208, -0.020965, -0.062965, 0.052466, 0.012466, -0.037663, 0.019068, -0.0031506),
    10: (-0.55648, 0.096023, -0.27786, 0.49935, -0.63845, 0.51876, -0.26001, 0.07666, -0.012074, 0.00078646),
    11: (-0.40416, 0.19602, -0.65778, 0.91959, -0.85953, 0.5859, -0.27617, 0.0821, -0.013578, 0.00094494),
    12: (10.145, 0.078801, -0.31796, 0.35728, -0.22417, 0.087618, -0.021891, 0.0033821, -0.00029355, 1.1056e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.252, 1.362, 1.5444),  # 1
    (-9.571, 0.109, None),
    (17.745, 0.249, 1.67),
    (3.515, 1.055, None),
    (-121.89, 0.522, 1.5346),  # 5
    (-185.273, 0.549, None),
    (8.249, 0.307, 1.5346),
    (4.164, 0.839, None),
    (-4.769, 0.546, 1.67),
    (-2.059, 0.04, None),  # 10
    (-2.391, 0.294, 1.5346),
    (42.771, 0.207, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.345, None),  # 14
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
