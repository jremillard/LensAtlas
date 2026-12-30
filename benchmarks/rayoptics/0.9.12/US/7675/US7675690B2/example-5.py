"""Zoom lens, 8 elements, 5.06 to 24.25 mm, f/3.39 to 5.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d8, d14, d16
    1: (0.65, 12.81, 2.79, 2.64),
    2: (4.6, 4.53, 8.13, 3.14),
    3: (15.76, 1.33, 8.51, 2.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.4006e-05, 4.74804e-08, -1.12302e-09, 6.63012e-12),
    5: (0.005, 0.00040346, -7.22829e-06, 6.48822e-08, -8.73779e-11),
    6: (-0.125, -0.000179384, 1.31075e-05, -1.16124e-06, 8.98567e-09),
    10: (-0.084, -0.000351732, 2.84641e-05, 5.84562e-06, 4.88769e-07),
    11: (0.0, 0.00177733, 5.54637e-05, 1.6188e-05, 5.93748e-07),
    15: (0.0, -4.8553e-05, 2.21564e-05, -1.01006e-06, 1.88543e-08),
}  # fmt: skip


def rows(d4, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (84.159, 0.8, 2.0017),  # 1
        (34.486, 0.1, None),
        (22.651, 2.64, 1.76802),
        (-68.862, d4, None),
        (-22.85, 0.87, 1.883),  # 5
        (5.672, 1.94, None),
        (11.112, 2.21, 1.94595),
        (35.757, d8, None),
        (0.0, 0.1, None),
        (4.712, 2.61, 1.58913),  # 10
        (-14.33, 0.1, None),
        (7.122, 1.4, 1.734),
        (38.362, 0.8, 2.00069),
        (3.667, d14, None),
        (14.436, 2.07, 1.7433),  # 15
        (-91.806, d16, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.35, None),  # 20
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
