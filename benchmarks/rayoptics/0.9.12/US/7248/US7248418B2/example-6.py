"""Zoom lens, 8 elements, 5.81 to 11.62 mm, f/2.58 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.29  # no value depends on it

POSITIONS = {  # d6, d14, d18, d20
    1: (6.18, 2.93, 0.5, 0.606468),
    2: (4.45, 1.53, 3.64, 0.592079),
    3: (0.98, 0.49, 8.14, 0.603715),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-14.6645, -0.000687569, -0.00068844, -3.5149e-05, -1.21669e-05),
    14: (0.703414, 0.0001176, -0.000453702, 1.23625e-05, -8.60067e-06),
    15: (-4707610.0, 0.00409016, -0.000472506, 0.000162987, -1.49799e-05),
    16: (-3933610.0, 0.00473146, -5.89916e-05, 0.000100802, -2.00945e-06),
}  # fmt: skip


def rows(d6, d14, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (31.228, 0.8, 1.696797),  # 1
        (6.56, 2.5, None),
        (0.0, 7.5, 1.696797),
        (0.0, 0.2, None),
        (17.09, 1.7, 1.719995),  # 5
        (-184.75, d6, None),
        (0.0, 0.7, None),
        (8.734, 1.7, 1.733997),
        (20.421, 0.4, None),
        (34.53, 1.7, 1.719995),  # 10
        (-8.541, 0.6, 1.800999),
        (12.151, 0.2, None),
        (7.827, 1.7, 1.48749),
        (-4.744, d14, None),
        (926.758, 1.5, 1.749497),  # 15
        (-1871.398, 0.5, None),
        (-7.786, 0.7, 1.729157),
        (12.012, d18, None),
        (0.0, 0.6, 1.51633),
        (0.0, d20, None),  # 20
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
