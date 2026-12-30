"""Miniature camera lens, 5 elements, 3.77 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1395, 0.012102, -0.036667, 0.39315, -2.0804, 6.6892, -13.121, 15.306, -9.7435, 2.5994),
    2: (46.977, -0.027793, -0.057954, 0.69367, -3.9192, 13.178, -27.278, 33.797, -22.932, 6.5363),
    3: (-99.0, -0.051598, 0.090695, 0.1861, -0.8408, 1.495, -1.2807, 0.44588, 0.0, 0.0),
    4: (88.9022, -0.049963, 0.16293, -0.22407, 0.61297, -1.2593, 1.3806, -0.5364, 0.0, 0.0),
    5: (-99.0, -0.14258, 0.061816, -0.6386, 3.1967, -10.21, 19.723, -22.568, 13.937, -3.4699),
    6: (23.7623, -0.10283, -0.031271, 0.12947, -0.5476, 1.3757, -2.1127, 1.9417, -0.98376, 0.21432),
    7: (99.0, -0.057902, -0.045163, -0.0060536, -0.019995, 0.0795, -0.11559, 0.088836, -0.033284, 0.0047711),
    8: (-0.1689, -0.0096767, 0.026784, -0.1697, 0.25786, -0.22869, 0.12635, -0.040954, 0.0070468, -0.00049604),
    9: (-99.0, -0.63104, 0.69131, -0.62813, 0.42856, -0.1953, 0.056985, -0.010203, 0.0010203, -4.3632e-05),
    10: (-7.4436, -0.2218, 0.19965, -0.12725, 0.055922, -0.016491, 0.003176, -0.0003828, 2.6205e-05, -7.7669e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4497, 0.5629, 1.5),  # 1
    (9.3699, 0.2096, None),
    (-18.7156, 0.21, 1.82),
    (8.9542, 0.3181, None),
    (-106.0898, 0.5246, 1.54),  # 5
    (-5.842, 0.5693, None),
    (-500.0, 0.6171, 1.54),
    (-2.876, 0.6, None),
    (2.7142, 0.21, 1.54),
    (0.8804, 0.35, None),  # 10
    (0.0, 0.11, 1.52),
    (0.0, 0.2184, None),  # 12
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
