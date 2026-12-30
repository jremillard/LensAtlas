"""Wide-angle lens, 6 elements, 4.54 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-6.8388, 0.15607, -0.059042, -0.12938, 0.51555, -0.87306, 0.86177, -0.507, 0.16463, -0.0228),
    2: (4.1056, -0.06977, 0.10047, -0.23321, 0.58377, -1.0043, 1.0562, -0.65249, 0.21738, -0.030206),
    3: (59.5195, -0.12166, 0.19955, -0.23942, 0.43632, -0.76248, 0.86512, -0.56243, 0.19042, -0.025782),
    4: (1.132, -0.067924, 0.10882, 0.30139, -1.8372, 5.1014, -8.32, 8.0247, -4.2076, 0.92456),
    5: (91.3618, -0.08145, 0.049906, -0.24198, 0.59057, -0.99863, 1.0267, -0.57832, 0.1435, -0.0042979),
    6: (0.0, -0.14088, 0.10994, -0.13065, -0.057497, 0.36279, -0.57378, 0.48735, -0.2123, 0.03638),
    7: (0.0, -0.23472, 0.17083, -0.27391, 0.5774, -0.92231, 0.85281, -0.42545, 0.10564, -0.010283),
    8: (-99.0, -0.17358, 0.066333, -0.044093, 0.096535, -0.16262, 0.1458, -0.070056, 0.017283, -0.0017109),
    9: (0.0, -0.00014118, -0.094436, 0.13706, -0.17036, 0.13864, -0.069965, 0.020925, -0.0033528, 0.00022019),
    10: (-1.3338, 0.048426, -0.051518, 0.043902, -0.041601, 0.026587, -0.0094182, 0.0018261, -0.0001829, 7.4129e-06),
    11: (-1.6514, -0.1928, 0.14216, -0.088445, 0.040433, -0.01151, 0.0019982, -0.00020734, 1.1863e-05, -2.8867e-07),
    12: (-18.2742, -0.086214, 0.04254, -0.016451, 0.0043047, -0.00072801, 7.5029e-05, -4.2388e-06, 1.01e-07, -7.2914e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7294, 0.738, 1.55),  # 1
    (6.9833, 0.1108, None),
    (12.6206, 0.23, 1.67),
    (4.2082, 0.3328, None),
    (22.7098, 0.441, 1.55),  # 5
    (83.0051, 0.1433, None),
    (12.0606, 0.2633, 1.67),
    (11.1154, 0.4179, None),
    (25.5059, 0.537, 1.55),
    (-2.4885, 0.6953, None),  # 10
    (-4.491, 0.4203, 1.54),
    (2.3007, 0.5833, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.224, None),  # 14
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
