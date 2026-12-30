"""Wide-angle lens, 6 elements, 4.57 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-6.5362, 0.14157, -0.044897, -0.052313, 0.13856, -0.1104, 0.011618, 0.03491, -0.020521, 0.0035343),
    2: (3.6922, -0.0703, 0.066364, -0.050411, 0.14087, -0.35137, 0.43971, -0.28869, 0.095815, -0.01275),
    3: (74.6304, -0.13864, 0.28694, -0.5361, 1.1601, -1.9341, 2.0653, -1.31, 0.44933, -0.064158),
    4: (2.1013, -0.086263, 0.23657, -0.3086, 0.19829, 0.53634, -1.6679, 2.0218, -1.1758, 0.27145),
    5: (97.8345, -0.089697, 0.19465, -1.0044, 3.0053, -5.5529, 6.2934, -4.2381, 1.5433, -0.23048),
    6: (0.0, -0.14099, -0.0025346, 0.37625, -1.225, 2.0257, -2.0253, 1.2316, -0.41649, 0.059549),
    7: (0.0, -0.22458, 0.10739, 0.03897, -0.23179, 0.34325, -0.33557, 0.22544, -0.086321, 0.013469),
    8: (28.9047, -0.16849, 0.078925, -0.055437, 0.074329, -0.091902, 0.066082, -0.025101, 0.0046676, -0.00031956),
    9: (0.0, -0.016359, -0.079288, 0.11158, -0.13649, 0.11499, -0.062212, 0.020179, -0.0034927, 0.00024565),
    10: (-1.5231, 0.030617, -0.027789, 0.010756, -0.0072445, 0.0066284, -0.0028885, 0.00061885, -6.4972e-05, 2.682e-06),
    11: (-0.9087, -0.1931, 0.13519, -0.083129, 0.038348, -0.010987, 0.0019103, -0.00019778, 1.126e-05, -2.7198e-07),
    12: (-14.507, -0.076295, 0.032511, -0.01034, 0.002077, -0.00023483, 9.5531e-06, 7.5053e-07, -9.4725e-08, 2.8389e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7495, 0.7489, 1.55),  # 1
    (7.1261, 0.0913, None),
    (13.5302, 0.23, 1.67),
    (4.2324, 0.3233, None),
    (14.2337, 0.5967, 1.55),  # 5
    (-800.0, 0.1252, None),
    (15.0374, 0.2781, 1.67),
    (18.8814, 0.3718, None),
    (-93.1644, 0.6195, 1.55),
    (-2.4132, 0.5372, None),  # 10
    (-5.511, 0.5205, 1.55),
    (2.0773, 0.6168, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.205579, None),  # 14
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
