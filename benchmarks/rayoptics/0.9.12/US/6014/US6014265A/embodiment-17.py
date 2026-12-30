"""Zoom lens, 6 elements, 32.31 to 121.27 mm, f/4.6 to 10.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11, d13
    1: (1.308, 2.137, 15.112, 6.458),
    2: (9.163, 7.795, 7.23, 27.256),
    3: (16.353, 13.105, 1.801, 63.798),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (-1.1382, 2.511e-05, 3.1102e-07, 1.2324e-09, -6.0277e-11, 2.099e-13),
    12: (-0.7202, 1.8054e-05, 2.0045e-07, -1.683e-09, -5.4279e-13, 2.1107e-14),
}  # fmt: skip


def rows(d4, d7, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-39.7441, 1.8754, 1.84666),  # 1
        (-210.6045, 0.2946, None),
        (115.2842, 2.9875, 1.48749),
        (-37.5782, d4, None),
        (15.6256, 2.0509, 1.72825),  # 5
        (26.2181, 2.5467, None),
        (0.0, d7, None),
        (-13.9564, 1.8289, 1.80518),
        (-22.6087, 2.145, None),
        (59.3377, 3.882, 1.51633),  # 10
        (-14.5766, d11, None),
        (-13.4744, 1.8754, 1.6968),
        (-504.2855, d13, None),  # 13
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
