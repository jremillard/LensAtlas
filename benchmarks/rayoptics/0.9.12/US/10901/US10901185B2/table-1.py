"""Miniature camera lens, 6 elements, 1.13 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.056  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-93.0722, -0.17553, 0.13183, -1.5464, 11.707, -51.788, 143.58, -245.0, 235.85, -97.92),
    4: (-1.5309, -0.31499, 0.34848, 5.5349, -48.811, 178.12, -20.732, -2150.2, 7021.6, -7431.1),
    6: (-1.6848, -0.26728, 1.0314, -5.8917, 57.324, -452.2, 2296.6, -6970.8, 11466.0, -7829.8),
    7: (-1.5284, -0.033988, -0.2041, -9.0532, 168.61, -1277.9, 5421.4, -13488.0, 18360.0, -10520.0),
    8: (4.3017, -0.42177, 3.3253, -45.561, 454.64, -2743.3, 10220.0, -23267.0, 29723.0, -16279.0),
    9: (-2.6867, -0.8982, 8.2369, -59.849, 319.49, -1164.9, 2819.8, -4343.9, 3852.7, -1494.4),
    10: (-4.7025, -0.89636, 7.3677, -44.222, 194.99, -596.49, 1251.1, -1718.3, 1382.6, -491.25),
    11: (43.4215, -0.91872, 3.4563, -6.6826, -5.9963, 92.279, -295.52, 487.86, -418.15, 145.73),
    12: (-3.4864, -0.20497, -0.47345, 1.5047, -2.2506, 2.3143, -1.8114, 1.0024, -0.30411, 0.028014),
    13: (-1.1525, -0.65593, 0.12997, 1.1861, -2.8995, 3.9187, -3.4197, 1.8808, -0.58525, 0.077585),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.5914, 0.45, 1.59),  # 1
    (0.8209, 0.5326, None),
    (-7.8417, 0.8717, 1.67),
    (-3.1689, 0.1751, None),
    (0.0, 0.03, None),  # 5
    (1.1395, 0.5628, 1.55),
    (-1.0353, 0.03, None),
    (-2.3335, 0.22, 1.65),
    (1.1473, 0.0713, None),
    (1.7261, 0.4709, 1.55),  # 10
    (-5.725, 0.3356, None),
    (0.6996, 0.2709, 1.54),
    (0.7335, 0.5697, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.271598, None),  # 15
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
