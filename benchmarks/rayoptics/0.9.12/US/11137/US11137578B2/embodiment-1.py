"""Miniature camera lens, 7 elements, 4.804 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.258, 0.000158, -0.000648, -0.00154, 0.0015, -0.000704, 0.000179, -2.57e-05),
    2: (-81.6, -0.0655, 0.0492, -0.0163, 0.00356, -0.00176, 0.000631, -7.38e-05),
    3: (4.8, -0.142, 0.0798, -0.0256, 0.008, -0.00592, 0.00252, -0.000361),
    4: (6.43, -0.0291, -0.0344, 0.0754, -0.0937, 0.0762, -0.0354, 0.00676),
    5: (45.1, -0.0581, 0.0517, -0.147, 0.181, -0.124, 0.0416, -0.00494),
    6: (-51.8, -0.0421, 0.0977, -0.196, 0.183, -0.101, 0.0311, -0.004),
    7: (23.6, -0.0697, 0.0919, -0.114, 0.0678, -0.0186, 0.00228, -0.000101),
    8: (6.46, -0.0608, 0.0307, -0.0308, 0.0124, 0.000775, -0.00168, 0.000323),
    9: (-67.6, -0.0113, -0.0129, 0.0388, -0.0421, 0.0189, -0.0039, 0.000311),
    10: (-8.25, -0.118, 0.0541, 0.0154, -0.0325, 0.0144, -0.00269, 0.000186),
    11: (-7.35, 0.0219, -0.107, 0.0904, -0.0412, 0.00981, -0.00116, 5.52e-05),
    12: (36.5, 0.0839, -0.128, 0.0758, -0.0253, 0.00474, -0.000458, 1.77e-05),
    13: (-0.223, -0.134, 0.0475, -0.00506, -0.000186, 8.67e-05, -7.02e-06, 1.9e-07),
    14: (-21.4, -0.0791, 0.0344, -0.00832, 0.00117, -9.65e-05, 4.41e-06, -8.59e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.342, 1.106, 1.5363),  # 1
    (4.957, 0.031, None),
    (3.988, 0.331, 1.6667),
    (3.764, 0.595, None),
    (10.796, 0.254, 1.6667),  # 5
    (5.92, 0.05, None),
    (13.897, 0.508, 1.7534),
    (-16.354, 0.443, None),
    (5.089, 0.307, 1.6407),
    (3.058, 0.173, None),  # 10
    (2.241, 0.549, 1.5462),
    (-23.99, 0.631, None),
    (-4.338, 0.48, 1.5363),
    (3.129, 0.535, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.029, None),  # 16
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
