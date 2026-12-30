"""Miniature camera lens, 6 elements, 2.233 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 4
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.14665, -0.08411, 0.047231, -0.016566, 0.003258, -0.00023364, 0.0, 0.0, 0.0),
    2: (0.0, 0.23182, -0.031398, -0.39357, 1.0592, -1.3606, 0.86713, -0.26361, 0.029994, 0.0),
    3: (0.0, -0.031783, -0.23344, 0.40524, -1.3705, 2.8334, -2.4314, 0.74634, 0.0, 0.0),
    4: (0.0, -0.012338, 0.19556, -2.2732, 10.321, -20.101, 17.414, 0.0, 0.0, 0.0),
    5: (0.0, -0.041217, -0.75516, 6.4606, -37.728, 123.5, -214.29, 151.49, 0.0, 0.0),
    6: (0.0, -0.27234, 0.17026, -0.49972, 0.96109, -2.5331, 3.7326, -2.6293, 0.0, 0.0),
    7: (0.0, -0.55346, 0.59706, -1.6248, 3.9839, -5.6367, 4.6147, -2.1147, 0.42685, 0.0),
    8: (0.0, -0.33865, 0.22297, -0.12094, 0.10962, -0.027144, -0.068871, 0.068558, -0.025295, 0.0034561),
    9: (0.0, 0.089425, -0.15171, 0.25761, -0.39773, 0.43297, -0.28479, 0.10891, -0.022511, 0.0019565),
    10: (-1.0, 0.33552, -0.62015, 0.97775, -1.1487, 0.94042, -0.50933, 0.17178, -0.032272, 0.0025608),
    11: (0.0, -0.14472, 0.03724, -0.00047131, -0.0065603, 0.0034063, -0.00084424, 0.0001141, -8.0738e-06, 2.3198e-07),
    12: (-4.7338, -0.068199, 0.028088, -0.0090051, 0.0019343, -0.00026295, 1.9922e-05, -4.6664e-07, -3.3148e-08, 1.7372e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (79.748, 0.5, 1.5439),  # 1
    (2.952, 0.448, None),
    (2.696, 0.263, 1.615),
    (3.847, 0.208, None),
    (-5000.0, 0.583, 1.5439),  # 5
    (-1.617, 0.288, None),
    (4.333, 0.24, 1.67),
    (2.562, 0.175, None),
    (-4.267, 1.234, 1.5439),
    (-0.819, 0.04, None),  # 10
    (2.63, 0.622, 1.6448),
    (0.823, 0.497, None),
    (0.0, 0.21, 1.5163),
    (0.0, 0.583, None),  # 14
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
