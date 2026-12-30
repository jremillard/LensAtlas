"""Miniature camera lens, 6 elements, 7.1 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.859, 0.02464, -0.00101, 0.00363, -0.00608, 0.00618, -0.00371, 0.0013, -0.00025, 2e-05),
    2: (-8.027, -0.08826, 0.2148, -0.2801, 0.2269, -0.1149, 0.03507, -0.00581, 0.00037, 1e-05),
    3: (5.517, -0.06757, 0.09076, 0.06592, -0.3721, 0.5231, -0.3782, 0.1538, -0.03357, 0.00307),
    4: (5.517, -0.0373, -0.09889, 0.6615, -1.447, 1.637, -1.002, 0.3132, -0.03592, -0.00163),
    5: (-14.48, -0.08554, -0.06161, 0.8075, -1.909, 2.301, -1.521, 0.5218, -0.06944, -0.00201),
    6: (-13.13, 0.00234, -0.1501, 0.6954, -1.505, 1.873, -1.346, 0.5121, -0.07901, -0.00077),
    7: (11.7, -0.1075, 0.00175, 0.4003, -1.158, 1.775, -1.783, 1.193, -0.5198, 0.1115),
    8: (0.8007, -0.0574, 0.03228, 0.2728, -0.6009, 0.6365, -0.3433, 0.05065, 0.02677, -0.00814),
    9: (-13.64, -0.02531, -0.09415, 0.00594, 0.1266, -0.1027, -0.07985, 0.166, -0.08972, 0.01639),
    10: (7.391, 0.03836, -0.1226, -0.115, 0.3164, -0.2696, 0.1021, -0.00596, -0.00668, 0.00136),
    11: (1.307, 0.06371, -0.01077, -0.2905, 0.4022, -0.2457, 0.0835, -0.01647, 0.00177, -8e-05),
    12: (5.645, -0.03018, 0.03297, -0.1023, 0.09862, -0.04548, 0.01113, -0.00134, 4e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.036, 1.515, 1.54),  # 1
    (-6.994, 0.03, None),
    (-37.965, 0.23, 1.66),
    (5.175, 0.111, None),
    (2.595, 0.253, 1.64),  # 5
    (2.063, 1.141, None),
    (-7.941, 0.264, 1.54),
    (5.542, 0.563, None),
    (-120.696, 0.515, 1.64),
    (-9.959, 0.329, None),  # 10
    (-4.043, 0.608, 1.54),
    (-7.371, 0.38, None),
    (0.0, 0.11, None),
    (0.0, 0.35, None),  # 14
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
