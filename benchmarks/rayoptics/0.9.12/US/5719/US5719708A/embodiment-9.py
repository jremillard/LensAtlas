"""Zoom lens, 12 elements, 9 to 72.01 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 12
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d11, d16, d24
    1: (1.5, 32.6041, 14.2571, 12.04739),
    2: (16.8044, 17.2999, 10.2962, 15.9757),
    3: (32.0733, 2.0, 10.7565, 15.53189),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -3.1464e-05, -6.7673e-08, -3.4952e-11),
    17: (0.0, -4.6831e-05, -5.7996e-08, -1.0817e-10),
}  # fmt: skip


def rows(d5, d11, d16, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (64.6954, 1.8, 1.85504),  # 1
        (42.2084, 5.5, 1.57098),
        (-280.6037, 0.1, None),
        (34.9796, 3.8403, 1.49845),
        (84.5985, d5, None),  # 5
        (248.166, 1.0, 1.57098),
        (13.0068, 7.4745, None),
        (-20.2922, 1.0, 1.62032),
        (22.8649, 0.2, None),
        (20.8259, 2.8, 1.84281),  # 10
        (54.3326, d11, None),
        (0.0, 1.1, None),
        (17.7996, 5.4995, 1.57098),
        (-49.6021, 0.6, None),
        (169.8839, 0.9, 1.65258),  # 15
        (31.3011, d16, None),
        (22.1068, 3.2, 1.65425),
        (-73.274, 1.0, None),
        (-1818.4423, 1.0, 1.74706),
        (27.5781, 0.5, None),  # 20
        (21.6927, 4.7382, 1.57098),
        (-38.8085, 0.1, None),
        (18.8198, 1.85, 1.63004),
        (11.5212, d24, None),  # 24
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
