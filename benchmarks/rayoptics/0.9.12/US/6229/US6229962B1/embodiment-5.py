"""Zoom lens, 11 elements, 5.2 to 29.98 mm, f/2.8 to 4.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d13, d16, d21
    1: (1.0, 21.01, 5.0, 17.972709),
    2: (17.43, 6.58, 3.0, 23.765516),
    3: (25.02, 1.0, 1.0, 31.269062),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -4.72715e-20, 2.08654e-06, -5.32415e-08, 1.13164e-09),
    18: (0.0, 0.000107593, 1.56693e-06, -2.26281e-08, 5.89758e-10),
}  # fmt: skip


def rows(d5, d13, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (337.57, 2.93, 1.80518),  # 1
        (42.309, 9.5, 1.60311),
        (-226.93, 0.1, None),
        (37.886, 5.0, 1.834),
        (120.528, d5, None),  # 5
        (35.26, 1.5, 1.7725),
        (9.8, 6.18, None),
        (-32.518, 1.01, 1.816),
        (16.139, 0.3, None),
        (14.0, 4.5, 1.84666),  # 10
        (-25.0, 0.8, None),
        (-17.059, 1.5, 1.7725),
        (75.779, d13, None),
        (0.0, 2.0, None),
        (-9.412, 1.0, 1.84666),  # 15
        (-13.64, d16, None),
        (25.424, 4.19, 1.52542),
        (-16.36, 7.09, None),
        (37.426, 1.0, 1.84666),
        (13.72, 5.0, 1.60311),  # 20
        (-20.381, d21, None),  # 21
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
