"""Miniature camera lens, 5 elements, 1.89 mm, f/2.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.092  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (15.735, 0.5423, -1.5656, 10.296, -54.399, 191.74, -436.78, 615.53, -489.34, 166.11),
    2: (2.2949, 1.0658, -7.5265, 143.26, -1656.5, 12275.0, -57428.0, 164510.0, -262530.0, 177700.0),
    4: (-1.3046, -0.086836, 0.50146, -26.684, 394.9, -3690.8, 21661.0, -79346.0, 165340.0, -150470.0),
    5: (3.5792, -0.77575, 0.35572, 6.34, -65.83, 291.65, -732.19, 890.15, -128.36, -554.93),
    6: (-15.8435, -0.65769, -0.26411, 12.565, -98.178, 426.28, -1142.5, 1861.2, -1672.8, 633.9),
    7: (1.8885, -0.40689, -0.63691, 7.7122, -33.814, 89.315, -150.43, 157.77, -93.431, 23.802),
    8: (52.6087, 0.16982, -0.5948, 1.1358, 1.6276, -11.398, 23.692, -25.872, 14.95, -3.611),
    9: (-1.0569, 0.087148, 0.065591, -0.37162, 0.20652, 1.0729, -2.532, 2.5848, -1.2818, 0.24294),
    10: (-2.2561, -0.71324, 0.73165, -0.9487, 1.0534, -0.84028, 0.42419, -0.11762, 0.015777, -0.0010236),
    11: (-3.2905, -0.38461, 0.45771, -0.43498, 0.31049, -0.15774, 0.054341, -0.011964, 0.0015103, -8.2679e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.2645, 0.23, 1.55),  # 1
    (1.338, 0.3123, None),
    (0.0, 0.0674, None),
    (6.244, 0.5176, 1.55),
    (-2.032, 0.1517, None),  # 5
    (2.0875, 0.2556, 1.67),
    (2.3534, 0.1858, None),
    (-7.1761, 0.8975, 1.54),
    (-0.8207, 0.03, None),
    (1.4187, 0.4493, 1.62),  # 10
    (0.61, 0.4931, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4375, None),  # 13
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
