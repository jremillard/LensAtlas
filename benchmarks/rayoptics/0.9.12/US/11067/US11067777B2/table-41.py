"""Miniature camera lens, 7 elements, 1.3 mm, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.064  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (8.3872, -0.0074484, 0.00018146, 2.1218e-05, -1.6507e-06, -3.565e-08),
    2: (-0.5053, 0.015942, -0.0020335, 0.0048605, -0.0018923, 2.1724e-05),
    3: (-1.4486, -0.0084429, -0.014517, 0.0018873, -0.0064166, 2.296e-28),
    4: (85.6668, -0.024558, -0.03315, -0.014564, 2.1676e-05, 0.0),
    5: (74.6697, -0.013827, -0.047338, -0.034528, 0.00028322, 0.0),
    6: (99.0, 0.011061, -0.02232, -0.028305, -0.00086762, 0.0),
    8: (-0.1739, -0.0061893, 0.0044227, -0.0029603, 0.0027664, 0.0),
    9: (3.6202, -0.059389, 0.035069, 0.022365, -0.0076794, 0.0),
    10: (6.1375, -0.050357, 0.023768, 0.030652, -0.013995, 0.0),
    11: (88.7482, 0.051637, 0.020798, 0.011826, -0.0031278, 0.0),
    12: (2.3462, -0.052543, -0.0096078, 0.0020843, -0.0054075, 0.0),
    13: (2.6429, -0.04219, 0.0061484, 0.0031427, -0.0018954, 0.0),
    14: (0.2911, -0.020163, -0.0021441, 0.003368, 0.0088409, 0.0),
    15: (99.0, -0.0091787, 0.0014391, 0.0025869, -0.00017348, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.485, 0.23, 1.54),  # 1
    (1.1911, 2.8528, None),
    (3.8454, 0.4484, 1.55),
    (-12.806, 0.0914, None),
    (-9.2138, 0.23, 1.67),  # 5
    (-26.111, 0.03, None),
    (0.0, 0.03, None),
    (1.8814, 0.7518, 1.55),
    (-3.4353, 0.4928, None),
    (-3.5099, 0.23, 1.67),  # 10
    (16.254, 0.03, None),
    (2.4791, 0.8314, 1.54),
    (-2.4871, 0.4065, None),
    (-1.4819, 0.23, 1.67),
    (-15.1467, 0.315, None),  # 15
    (0.0, 0.0, None),
    (0.0, 0.3, None),  # 17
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
