"""Miniature camera lens, 7 elements, 4.05 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.6919, -0.043851, 0.024308, -0.093954, 0.15825, -0.19274, 0.15963, -0.081162, 0.022772, -0.0027159),
    2: (-8.0922, -0.0090807, -0.16499, 0.29365, -0.35015, 0.36199, -0.28783, 0.14996, -0.044254, 0.0055432),
    3: (-1.3306, -0.13231, 0.15382, -0.27004, 0.58934, -0.81559, 0.7323, -0.42235, 0.14189, -0.02107),
    4: (-98.6901, -0.20954, 0.55538, -0.90651, 0.87838, -0.44566, 0.060552, 0.040697, -0.01509, 0.00032582),
    5: (0.6328, -0.33839, 0.65536, -0.74195, 0.055488, 1.2476, -1.9759, 1.5019, -0.59358, 0.097701),
    6: (0.2446, -0.031617, -0.14859, 1.2218, -3.8295, 7.2965, -8.7909, 6.5648, -2.7676, 0.50453),
    7: (75.5805, -0.091614, 0.3299, -1.7443, 5.7434, -12.183, 16.514, -13.794, 6.4662, -1.2998),
    8: (94.0966, -0.17885, 0.28066, -0.99251, 2.5979, -4.6795, 5.3621, -3.7165, 1.4223, -0.23001),
    9: (-42.8807, -0.23924, 0.43751, -1.4155, 3.3717, -5.3032, 5.1761, -3.0107, 0.95057, -0.1244),
    10: (74.7991, -0.17938, 0.19148, -0.46466, 0.93545, -1.197, 0.93417, -0.43515, 0.11142, -0.012034),
    11: (97.8058, -0.036485, -0.079734, -0.0017313, 0.088564, -0.086547, 0.033314, -0.0044911, 0.0, 0.0),
    12: (-4.6973, 0.11102, -0.28331, 0.22606, -0.11664, 0.056327, -0.021981, 0.005384, -0.00070714, 3.8048e-05),
    13: (-1.5009, -0.10233, -0.17092, 0.23671, -0.11636, 0.03067, -0.0046851, 0.00040171, -1.6398e-05, 1.6554e-07),
    14: (-7.4385, -0.2093, 0.15863, -0.08786, 0.036798, -0.011364, 0.0024215, -0.00033081, 2.5833e-05, -8.7002e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.987, 0.3509, 1.54),  # 1
    (1.6088, 0.0436, None),
    (1.4421, 0.7389, 1.55),
    (4.6415, 0.025, None),
    (2.7164, 0.22, 1.67),  # 5
    (2.6486, 0.3626, None),
    (27.16, 0.419, 1.55),
    (16.9515, 0.1049, None),
    (11.9713, 0.3237, 1.67),
    (13.1765, 0.2121, None),  # 10
    (17.7176, 0.6683, 1.55),
    (-1.5303, 0.2033, None),
    (-2.8063, 0.3, 1.54),
    (1.7008, 0.6162, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.1748, None),  # 16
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
