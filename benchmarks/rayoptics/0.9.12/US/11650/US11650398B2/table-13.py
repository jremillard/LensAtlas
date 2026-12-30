"""Miniature camera lens, 6 elements, 7.01 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.0042808, -0.0043537, 0.0085235, -0.012219, 0.011225, -0.0058216, 0.0015905, -0.00019434, 5.1391e-06),
    2: (0.0, -0.00060718, -0.012776, 0.02596, -0.037383, 0.039561, -0.026405, 0.010237, -0.0021038, 0.0001766),
    3: (-0.1459, 0.0059223, 0.00017295, -0.023466, 0.069152, -0.10295, 0.090761, -0.048273, 0.014121, -0.0017351),
    4: (-0.3211, -0.038389, 0.032841, 0.068138, -0.22366, 0.28443, -0.20856, 0.091957, -0.022522, 0.0023157),
    5: (24.2732, -0.031419, 0.038835, 0.082266, -0.24948, 0.29497, -0.18848, 0.065416, -0.0098511, 0.0),
    6: (3.4376, -0.00015364, 0.0084578, 0.011793, 0.15121, -0.64374, 1.1422, -1.0593, 0.51285, -0.1031),
    8: (-99.0, -0.059056, -0.06291, 0.30069, -0.75776, 1.2476, -1.2941, 0.82659, -0.29279, 0.043473),
    9: (82.0785, -0.054051, -0.074321, 0.29373, -0.66321, 0.96102, -0.86757, 0.47422, -0.14226, 0.017848),
    10: (18.3382, 0.019342, -0.065206, 0.084876, -0.11121, 0.094608, -0.052068, 0.017218, -0.0030264, 0.00021545),
    11: (0.0, 0.021785, -0.037261, 0.028105, -0.02238, 0.010947, -0.0035595, 0.00073747, -8.4167e-05, 3.9414e-06),
    12: (27.1947, -0.10071, 0.021119, -0.0047803, 0.0025968, -0.0018017, 0.00054528, -7.7692e-05, 5.2855e-06, -1.3925e-07),
    13: (-2.6073, -0.10288, 0.034786, -0.010151, 0.0021048, -0.00031191, 3.006e-05, -1.7014e-06, 5.0136e-08, -5.7989e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.8047, 0.3428, 1.55),  # 1
    (3.6845, 0.12, None),
    (2.2296, 0.777, 1.55),
    (13.8439, 0.0443, None),
    (8.1665, 0.342, 1.67),  # 5
    (3.0095, 0.27, None),
    (0.0, 0.2981, None),
    (60.7511, 0.3259, 1.55),
    (17.9187, 0.9168, None),
    (-7.4787, 0.4367, 1.67),  # 10
    (-4.0639, 0.5811, None),
    (11.159, 0.5535, 1.55),
    (3.0414, 1.4325, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.3137, None),  # 15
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
