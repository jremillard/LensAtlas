"""Projection lens, 6 elements, 6.4 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-4382.0041, 0.01374, -0.0042667, 0.0017178, 5.1697e-06, -5.6601e-05, -6.366e-06, 3.7446e-07, -1.1938e-07, -6.4456e-08, 3.0639e-08, 2.3035e-08, -4.8784e-09, 1.5632e-11, 0.0, -2.4726e-24, -5.2902e-26, -9.8365e-28, -9.8365e-30),
    4: (-7.5033, 0.015023, -0.0061064, 0.0033714, 0.00024609, -0.00010935, -6.0411e-05, -1.0029e-05, 3.525e-06, 1.8579e-06, 7.731e-08, -2.2504e-07, 3.1866e-08, 1.3191e-10, -1.0634e-23, -5.2902e-24, -1.0373e-25, -9.8365e-28, -9.8365e-30),
    11: (-219.0914, -0.00059354, 0.00033178, -0.00023141, 2.1536e-05, -9.4797e-07, -9.9913e-08, 6.1194e-08, 1.5727e-08, -6.9289e-10, -8.2852e-10, -2.2182e-10, -8.2158e-12, 6.8343e-12, 1.9891e-12, -2.7372e-13, -5.92e-26, -2.9846e-28, -1.0373e-29),
    12: (-885.7652, -0.00087947, -0.00038181, -7.6683e-05, -4.117e-06, 3.7916e-06, 3.5196e-07, -4.6215e-08, -1.826e-08, -2.0656e-09, 8.7341e-11, 5.385e-11, 8.1216e-12, -1.9018e-14, -1.2708e-13, -7.8064e-16, -5.92e-26, -2.841e-28, 6.7005e-30),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.724, 1.0, 1.5891),  # 1
    (5.922, 2.946, None),
    (60.287, 1.0, 1.8061),
    (7.405, 3.436, None),
    (14.999, 4.679, 1.62),  # 5
    (-8.793, 1.212, None),
    (0.0, 6.753, None),
    (34.598, 1.006, 1.8467),
    (7.125, 7.014, 1.497),
    (-8.624, 0.2, None),  # 10
    (39.485, 2.646, 1.8061),
    (-71.592, 0.944, None),
    (0.0, 13.6, 1.5163),
    (0.0, 0.0174486, None),  # 14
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
