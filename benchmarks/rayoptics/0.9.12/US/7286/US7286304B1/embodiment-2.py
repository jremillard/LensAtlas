"""Zoom lens, 13 elements, 1 to 14.105 mm, f/2.86 to 4.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d14, d17, d24
    1: (0.171, 4.539, 1.605, 1.778, 0.449, 0.177654),
    2: (1.701, 2.518, 1.319, 1.223, 1.611, 0.177584),
    3: (3.114, 1.34, 1.158, 0.697, 2.661, 0.177703),
    4: (4.452, 0.693, 1.075, 0.776, 2.733, 0.177452),
    5: (5.121, 0.571, 0.285, 3.296, 1.74, 0.179327),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -0.00195289, 0.000996592, -0.00452079, 0.0034816),
    12: (0.0, -0.00691555, 0.00384528, -0.00598708, 0.00329867),
    15: (0.0, -0.00679746, -0.00111337, 0.00190339, -0.00118063),
    20: (0.0, -0.0111597, 0.00318369, -0.00371284, 0.00116364),
}  # fmt: skip


def rows(d5, d10, d11, d14, d17, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (10.5467, 0.276, 1.90366),  # 1
        (5.5755, 1.065, 1.497),
        (-48.9373, 0.038, None),
        (4.8926, 0.75, 1.603),
        (20.8886, d5, None),  # 5
        (11.1408, 0.133, 1.883),
        (1.4287, 0.951, None),
        (-3.2164, 0.114, 1.48749),
        (2.0242, 0.42, 1.84666),
        (7.4083, d10, None),  # 10
        (0.0, d11, None),
        (4.179, 0.552, 1.6935),
        (-2.6765, 0.114, 1.7552),
        (-6.1128, d14, None),
        (-5.4223, 0.27, 1.58313),  # 15
        (-1.8453, 0.076, 1.90366),
        (-2.496, d17, None),
        (23.8024, 0.095, 1.883),
        (2.8536, 0.285, None),
        (2.3608, 0.666, 1.58313),  # 20
        (-2.4097, 0.095, 1.84666),
        (-4.0464, 1.776, None),
        (0.0, 0.152, 1.5168),
        (0.0, d24, None),  # 24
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
