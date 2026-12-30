"""Zoom lens, 9 elements, 6.44 to 45.47 mm, f/2.84 to 4.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d10, d17, d21
    1: (1.0, 17.52, 4.53, 6.66),
    2: (7.34, 5.83, 16.41, 6.48),
    3: (15.05, 0.5, 25.68, 2.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 2.44242e-05, -3.45144e-08, 0.0, 0.0),
    5: (0.0, 0.00020168, -2.64128e-06, 8.65607e-09, 1.18229e-10),
    6: (0.0, -0.000201118, -1.22817e-06, -1.43653e-07, -7.10098e-10),
    12: (0.0, -7.0131e-05, -2.52348e-06, 1.89707e-07, 0.0),
    13: (0.0, 0.00012803, -1.47197e-06, 2.01652e-07, 0.0),
    20: (0.0, 5.17251e-05, -2.00697e-05, 7.68022e-07, 0.0),
    21: (0.0, 0.000571194, -1.22472e-05, -1.28119e-07, 2.46792e-08),
}  # fmt: skip


def rows(d4, d10, d17, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (244.854, 1.15, 1.92286),  # 1
        (38.88, 0.1, None),
        (21.3, 3.39, 1.7433),
        (-51.449, d4, None),
        (-21.64, 0.9, 1.8061),  # 5
        (7.06, 1.76, None),
        (11.751, 2.05, 1.92286),
        (24.727, 0.5, None),
        (0.0, 10.2, None),
        (0.0, d10, None),  # 10
        (0.0, 0.4, None),
        (10.274, 2.8, 1.58313),
        (-29.469, 0.16, None),
        (9.245, 3.83, 1.48749),
        (-52.56, 0.26, None),  # 15
        (199.572, 0.55, 1.834),
        (6.042, d17, None),
        (-17.085, 0.65, 1.84666),
        (26.75, 0.1, None),
        (10.841, 3.14, 1.6935),  # 20
        (-10.117, d21, None),
        (0.0, 1.0, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.6, None),  # 25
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
