"""Zoom lens, 19 elements, 7.26001 to 74.74863 mm, f/2.8 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d13, d16, d21, d24, d29, d36
    1: (1.71542, 44.90072, 19.05859, 1.5, 8.15011, 4.65995, 1.18037e-05),
    2: (30.14291, 12.40034, 8.36633, 12.212, 6.36382, 6.4265, 9.51448e-05),
    3: (58.15917, 2.55088, 0.99888, 22.72088, 5.19171, 4.45718, 0.000597095),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -7.0043e-06, -5.4249e-09, 3.0262e-12),
    17: (0.0, -1.8414e-05, -1.4788e-08, 5.9114e-11),
    25: (0.0, -2.1192e-05, -1.369e-08, 1.3573e-10),
}  # fmt: skip


def rows(d6, d13, d16, d21, d24, d29, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (125.0583, 2.6, 1.84666),  # 1
        (75.8265, 0.2052, None),
        (78.8734, 6.6854, 1.497),
        (-1567.5318, 0.2, None),
        (66.2728, 5.0118, 1.6968),  # 5
        (235.6712, d6, None),
        (304.4445, 1.7, 1.7725),
        (16.9298, 8.3012, None),
        (-67.4212, 1.5, 1.7725),
        (58.4741, 4.0559, None),  # 10
        (-33.1641, 1.179, 1.48749),
        (123.446, 4.7343, 1.68893),
        (-32.8044, d13, None),
        (-13.3788, 1.3, 1.7725),
        (-14.1982, 0.9997, None),  # 15
        (0.0, d16, None),
        (21.1913, 5.3343, 1.497),
        (-53.8005, 0.3147, None),
        (53.605, 1.101, 1.8061),
        (16.084, 5.1135, 1.497),  # 20
        (-142.9938, d21, None),
        (-42.8783, 0.9, 1.51633),
        (13.9697, 3.3288, 1.84666),
        (21.2945, d24, None),
        (31.1501, 4.3266, 1.497),  # 25
        (-23.5905, 0.15, None),
        (911.4978, 4.2792, 1.618),
        (-15.3539, 1.0, 1.84666),
        (-50.569, d29, None),
        (0.0, 16.0, 1.51633),  # 30
        (0.0, 1.0, None),
        (0.0, 2.6, 1.5477),
        (0.0, 1.0, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.24, None),  # 35
        (0.0, d36, None),  # 36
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
