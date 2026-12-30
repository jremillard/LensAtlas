"""Zoom lens, 14 elements, 9.021 to 53.5 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 14
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d13, d19, d26
    1: (1.5, 24.1218, 8.0314, 9.160044),
    2: (13.9496, 11.6573, 5.487, 11.768066),
    3: (23.5866, 2.0011, 7.3615, 10.17073),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -4.3008e-05, -8.4119e-08, 3.6356e-10, 1.0691e-11),
    20: (0.0, -0.00013801, -5.2879e-07, -1.2905e-09, -1.045e-10),
}  # fmt: skip


def rows(d5, d13, d19, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (52.3846, 1.8, 1.84281),  # 1
        (35.2212, 5.3, 1.6052),
        (-331.6776, 0.1, None),
        (29.6916, 3.8008, 1.43985),
        (76.5519, d5, None),  # 5
        (77.7855, 1.0, 1.62032),
        (12.7997, 3.8497, None),
        (-39.1256, 1.0, 1.62032),
        (58.6801, 0.2, None),
        (16.3054, 2.2005, 1.84281),  # 10
        (45.4293, 1.4, None),
        (-22.4548, 1.0092, 1.62032),
        (30.1883, d13, None),
        (0.0, 1.0, None),
        (14.3177, 2.0, 1.62032),  # 15
        (180.6061, 0.1, None),
        (11.6767, 2.5656, 1.64254),
        (-53.0273, 0.9, 1.63004),
        (9.1445, d19, None),
        (22.8697, 2.4398, 1.69979),  # 20
        (-39.9919, 0.8017, 1.67158),
        (30.5, 0.1, None),
        (13.4165, 3.0355, 1.65425),
        (-27.6806, 0.1, None),
        (17.899, 1.5019, 1.63004),  # 25
        (8.28, d26, None),  # 26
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
