"""Camera lens, 8 elements, 3.92 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0233, -0.00146, 0.02556, -0.10971, 0.32167, -0.58036, 0.656, -0.44995, 0.17144, -0.02806),
    3: (-94.5715, -0.00686, -0.028, 0.29746, -1.0468, 2.1305, -2.6256, 1.9071, -0.74569, 0.12069),
    4: (-87.0628, -0.04621, 0.040693, -0.11675, 0.87448, -2.9009, 5.3146, -5.6029, 3.1899, -0.75487),
    5: (6.067, -0.09038, 0.04697, 0.036445, -0.43321, 2.264, -7.2929, 13.286, -12.613, 4.9079),
    6: (-99.0, -0.02685, -0.20917, 1.3309, -7.6452, 25.335, -51.729, 63.953, -44.136, 13.197),
    7: (27.6823, 0.005889, 0.11253, 0.24516, -7.3762, 30.246, -58.343, 59.783, -31.388, 6.6681),
    8: (60.359, -0.0762, 0.40507, -0.81338, -3.8417, 22.316, -45.715, 46.807, -24.05, 4.9519),
    9: (58.1909, -0.20134, 1.101, -3.2292, 4.4062, -2.1744, -0.59691, 0.5272, 0.33383, -0.21043),
    10: (74.6613, -0.20094, 1.114, -3.149, 4.9077, -5.1575, 4.508, -3.4133, 1.7231, -0.38969),
    11: (-61.6234, -0.09968, 0.16202, -0.17886, 0.16613, -0.25042, 0.35782, -0.27847, 0.10502, -0.01533),
    12: (-18.5077, -0.02074, -0.05267, 0.00969, -0.00903, 0.038417, -0.04118, 0.017606, -0.00268, 0.0),
    13: (-85.2838, 0.055003, -0.09874, 0.022042, 0.023233, -0.01915, 0.00576, -0.00073, 2.43e-05, 0.0),
    14: (-99.0, 0.072113, -0.16696, 0.12898, -0.07016, 0.026318, -0.00602, 0.000745, -3.8e-05, 0.0),
    15: (-99.0, 0.049279, -0.10858, 0.073237, -0.02988, 0.007339, -0.00102, 7.27e-05, -2e-06, 0.0),
    16: (-19.4557, -0.1247, 0.00887, 0.023481, -0.01206, 0.00289, -0.00038, 2.65e-05, -7.6e-07, 0.0),
    17: (-0.7818, -0.21696, 0.10134, -0.04011, 0.011013, -0.00195, 0.000209, -1.2e-05, 3.12e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4749, None),  # 1
    (1.5123, 0.6364, 1.55),
    (6.8568, 0.1135, None),
    (5.5906, 0.2584, 1.67),
    (3.1716, 0.2396, None),  # 5
    (146.8612, 0.3149, 1.55),
    (-5.6056, 0.025, None),
    (-7.9, 0.2085, 1.65),
    (-8.7, 0.0262, None),
    (-10.1964, 0.2, 1.66),  # 10
    (31.8006, 0.3201, None),
    (6.0174, 0.3365, 1.67),
    (9.5877, 0.1401, None),
    (15.4711, 0.4722, 1.66),
    (4.7948, 0.0824, None),  # 15
    (2.2737, 0.6798, 1.54),
    (1.6633, 0.307, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.2853, None),  # 19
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
