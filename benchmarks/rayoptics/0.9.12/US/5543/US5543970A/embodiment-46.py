"""Zoom lens, 8 elements, 37.9 to 6.7 mm, f/2.41 to 2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16, d18
    1: (17.152, 1.0, 2.5, 0.4, 5.5, 0.208264),
    2: (9.501, 8.651, 2.187, 2.713, 3.5, 0.205236),
    3: (1.5, 16.652, 3.294, 3.606, 1.5, 0.205316),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 3.4437e-06, -1.9202e-08, 8.9387e-11, 1.1981e-12, -3.8261e-14),
    8: (0.0, -0.00019006, -4.4715e-06, 1.6589e-07, -9.5426e-10, -2.1443e-10),
    11: (0.0, 0.00044701, 4.6063e-06, 3.6029e-08, 5.2327e-09, 3.7521e-11),
    14: (0.0, 0.00019113, -6.8146e-07, -1.0682e-07, -8.7764e-10, 1.2303e-11),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (17.494, 0.8, 1.84666),  # 1
        (12.669, 0.8, None),
        (13.442, 4.5, 1.6968),
        (248.42, d4, None),
        (-75.493, 0.9, 1.7725),  # 5
        (6.45, 3.0, None),
        (345.541, 2.5, 1.8335),
        (-29.852, d8, None),
        (0.0, d9, None),
        (18.002, 1.5, 1.6968),  # 10
        (-42.705, 1.3, None),
        (48.229, 0.9, 1.84666),
        (10.189, 4.0, 1.6968),
        (-8.456, d14, None),
        (100.0, 0.9, 1.7725),  # 15
        (8.771, d16, None),
        (0.0, 5.5, 1.5168),
        (0.0, d18, None),  # 18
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
