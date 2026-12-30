"""Miniature camera lens, 7 elements, 4.25 mm, f/1.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.7598, 0.031177, -0.011008, 0.023364, -0.03708, 0.03104, -0.015055, 0.0036838, -0.00033778, 0.0),
    2: (-24.3708, 0.041646, 0.013945, -0.080924, 0.052204, -0.01416, 0.0043218, -0.0020612, 0.00040848, 0.0),
    3: (-5.9284, -0.073662, 0.14795, -0.23905, 0.21203, -0.1189, 0.047869, -0.012627, 0.0015218, 0.0),
    4: (-3.853, -0.082524, 0.16766, -0.26288, 0.27581, -0.17813, 0.066698, -0.010067, -0.000486, 0.0),
    5: (0.4289, -0.055627, 0.028673, -0.00052592, -0.092455, 0.17659, -0.16302, 0.079165, -0.015812, 0.0),
    6: (5.0, -0.01548, 0.0049773, -0.06802, 0.14936, -0.20304, 0.15682, -0.061372, 0.0092323, 0.0),
    8: (5.0, -0.11006, 0.18973, -0.82963, 2.1588, -3.6614, 3.9601, -2.6023, 0.9516, -0.14991),
    9: (5.0, -0.14063, 0.20425, -0.46558, 0.62004, -0.51594, 0.25959, -0.050349, -0.010104, 0.0041242),
    10: (-99.0, -0.10653, 0.14984, -0.087116, -0.16328, 0.27403, -0.20912, 0.11445, -0.042087, 0.0068422),
    11: (-86.3823, -0.14597, 0.12989, 0.025213, -0.14615, 0.053189, 0.057403, -0.05351, 0.016305, -0.001754),
    12: (-99.0, 0.18204, -0.61383, 0.8412, -0.73857, 0.40131, -0.13397, 0.026826, -0.0029419, 0.00013424),
    13: (-99.0, 0.10686, -0.29825, 0.30066, -0.19259, 0.07903, -0.020406, 0.003202, -0.00027995, 1.0564e-05),
    14: (-66.3682, -0.22256, 0.088659, -0.014963, 0.00096035, -7.8674e-08, 6.9541e-06, -1.6004e-06, 6.2513e-08, 1.2253e-09),
    15: (-10.4359, -0.12483, 0.059947, -0.02301, 0.0071448, -0.001604, 0.00023117, -1.9624e-05, 8.7694e-07, -1.5589e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9304, 0.6601, 1.55),  # 1
    (4.3163, 0.0581, None),
    (2.8513, 0.25, 1.67),
    (1.7356, 0.1598, None),
    (2.1887, 0.5951, 1.55),  # 5
    (18.5223, 0.0112, None),
    (0.0, 0.4352, None),
    (-142.6097, 0.3115, 1.67),
    (512.7694, 0.2361, None),
    (-21.2564, 0.3, 1.55),  # 10
    (-3.5292, 0.1622, None),
    (-17.1131, 0.3757, 1.67),
    (11.173, 0.1809, None),
    (3.0648, 0.4597, 1.54),
    (1.4098, 0.2265, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.55, None),  # 17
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
