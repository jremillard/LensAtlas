"""Miniature camera lens, 6 elements, 2.88 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.2632, 0.01003, 0.05565, -0.20173, -0.13435, 2.0282, -3.6199),
    3: (-4.3821, -0.16068, 0.50197, -0.78514, -0.6166, 0.66948, -0.34242),
    4: (-6.5892, -0.30915, 0.60909, -0.9851, -0.000544, 0.014441, -1.9141),
    5: (-7.3546, -0.18133, 0.29666, -0.42285, 0.055311, -0.29656, 0.12347),
    6: (0.67839, -0.13561, -0.025469, 0.069927, -0.12884, -0.16712, 0.021664),
    7: (-24.213, -0.022254, -0.17086, 0.037067, -0.0089276, -0.011985, 0.020987),
    8: (-2.1084, 0.37856, -0.8594, 1.1553, -0.91154, 0.59648, -0.22241),
    9: (-3.0711, 0.15794, -0.26359, 0.33387, -0.23983, 0.13231, -0.036715),
    10: (-12.514, -0.17171, 0.18647, -0.0915, 0.01194, 0.00064114, -0.00014724),
    11: (-7.2227, -0.043556, 0.0055584, 0.10479, -0.086325, 0.025952, -0.0027761),
    12: (-10.081, -0.11032, 0.03245, -0.0057854, 0.00039699, 0.00012193, -1.8914e-05),
    13: (-4.5423, -0.085894, 0.026588, -0.0066392, 0.0010344, -0.00013833, 1.1328e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.072, None),  # 1
    (1.972, 0.321, 1.544),
    (2.613, 0.083, None),
    (1.683, 0.24, 1.64),
    (1.489, 0.147, None),  # 5
    (2.576, 0.57, 1.544),
    (-2.89, 0.264, None),
    (-0.563, 0.251, 1.64),
    (-1.01, 0.074, None),
    (5.018, 0.592, 1.544),  # 10
    (-1.111, 0.051, None),
    (1.614, 0.404, 1.544),
    (0.69, 0.5, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.603, None),  # 15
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
