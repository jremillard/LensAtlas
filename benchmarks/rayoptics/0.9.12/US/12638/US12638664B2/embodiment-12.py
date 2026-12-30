"""Microscope built into a smartphone, 1x, embodiment 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.078  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-4.76, 0.24, -0.149, 0.0675, -0.011, -0.00165, 0.00045, 0.0),
    4: (-20.0, 0.347, -0.203, 0.0453, -0.00376, 0.0, 0.0, 0.0),
    5: (-1.0, -0.235, 0.227, -0.0731, 0.00779, 0.000382, 0.0, 0.0),
    6: (-1.99, 0.0134, 0.0528, 0.0171, -0.000385, -0.0034, 0.0, 0.0),
    7: (3.1, 0.209, -0.174, 0.156, -0.0609, 0.0, 0.0, 0.0),
    8: (-1.0, 0.193, -0.089, 0.401, -0.469, 0.00793, 0.72, -0.734),
    9: (-4.45, 0.0159, -0.596, 0.715, -0.686, 0.0, 0.0, 0.0),
    10: (-20.0, 0.286, -0.729, 0.935, -0.345, 0.0, 0.0, 0.0),
    11: (-1.0, 0.0785, -0.396, 0.737, -1.03, 0.0, 0.0, 0.0),
    12: (0.034, -0.0201, -0.074, 0.145, 0.513, -0.0127, 0.0, 0.0),
    14: (-0.337, 0.00614, 0.00904, -0.0216, 0.0227, -0.0281, 0.00664, -0.0066),
    15: (0.0, -0.0053, -0.0406, 0.0214, -0.0485, 0.0045, -0.00259, 0.00888),
    16: (0.0, -0.0174, -0.0177, 0.0222, -0.0367, -0.0322, 0.0715, -0.0185),
    17: (-1.95, 0.0143, 0.0101, 0.06, -0.113, 0.0813, 0.0176, -0.0175),
    18: (12.8, -0.0743, -0.00688, 0.0588, -0.105, 0.0502, -0.00933, 0.0159),
    19: (-29.4, -0.363, 0.411, -0.296, 0.15, -0.0473, -0.00906, 0.0108),
    20: (-6.57, -0.322, 0.302, -0.0173, -0.0657, -0.0157, 0.035, -0.00988),
    21: (-3.74, -0.15, 0.102, -0.0139, 0.00237, -0.00286, 0.000757, -5.47e-05),
    22: (-14.1, -0.146, 0.0438, -0.00363, -0.000438, 0.000103, -6.37e-06, 1.16e-07),
    23: (-5.52, -0.0782, 0.0238, -0.0055, 0.000672, -1.31e-05, -6.9e-06, 5.82e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, 1.52),  # 1
    (0.0, 0.5, None),
    (-0.75188, 0.275, 1.54),
    (-1.6129, 0.222, None),
    (-50.0, 0.275, 1.54),  # 5
    (-3.1348, 0.45, None),
    (2.3041, 0.671, 1.54),
    (6.7114, 0.454, None),
    (-1.3459, 0.216, 1.63),
    (-3.69, 0.116, None),  # 10
    (-25.0, 0.322, 1.54),
    (-1.1876, 0.213, None),
    (0.0, 0.259, None),
    (1.6863, 0.403, 1.54),
    (165.84, 0.077, None),  # 15
    (7.6923, 0.23, 1.64),
    (2.7174, 0.409, None),
    (-7.9365, 0.58, 1.54),
    (-1.9531, 0.254, None),
    (-0.90909, 0.494, 1.64),  # 20
    (-1.443, 0.052, None),
    (1.6667, 0.842, 1.54),
    (1.4793, 0.5, None),
    (0.0, 0.3, 1.517),
    (0.0, 1.05, None),  # 25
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
