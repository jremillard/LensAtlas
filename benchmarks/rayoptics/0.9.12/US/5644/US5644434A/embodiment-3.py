"""Zoom lens, 6 elements, 28.7 to 56 mm, f/3.62 to 6.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d12
    1: (18.5, 12.481, 10.148002),
    2: (11.756, 7.217, 22.30509),
    3: (1.314, 4.2, 35.273365),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    5: (0.0, 0.0, -0.00052004, 0.0, -1.6282e-06, 0.0, -1.7228e-08, 0.0, -1.4369e-10, 0.0, 0.0),
    6: (0.0, 0.0, -0.00044161, 0.0, 7.6249e-07, 0.0, 2.2617e-08, 0.0, 1.273e-10, 0.0, 0.0),
    9: (0.0, 5.5964e-05, 2.7477e-05, 2.2326e-06, -2.6809e-07, -7.6841e-08, 2.6384e-08, -2.2849e-09, 9.2719e-11, -3.2029e-12, 3.0877e-13),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-618.001, 1.0, 1.6968),  # 1
        (19.043, 1.131, None),
        (19.247, 4.8, 1.807),
        (51.488, d4, None),
        (30.537, 2.819, 1.70055),  # 5
        (12.493, 0.627, None),
        (19.009, 4.501, 1.48749),
        (-9.911, d8, None),
        (-89.543, 3.35, 1.5834),
        (-26.69, 4.576, None),  # 10
        (-10.309, 1.0, 1.51823),
        (1784.089, d12, None),  # 12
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
