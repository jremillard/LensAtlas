"""Zoom lens, 8 elements, 28.8 to 68 mm, f/3.6 to 4.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d17
    1: (37.0103, -0.4788, 44.5985),
    2: (11.504, 7.8712, 54.3861),
    3: (2.3319, 11.2712, 66.3859),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.484e-05, 2.129e-08, -2.238e-11, 1.89e-13),
}  # fmt: skip


def rows(d6, d16, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (155.838, 1.8, 1.77279),  # 1
        (19.821, 4.9, None),
        (38.781, 2.0, 1.50137),
        (22.728, 4.4, None),
        (30.993, 5.4, 1.68893),  # 5
        (123.147, d6, None),
        (0.0, 1.0, None),
        (45.667, 4.0, 1.6968),
        (-401.126, 0.1, None),
        (34.989, 3.0, 1.49782),  # 10
        (89.594, 0.1, None),
        (23.343, 6.0, 1.5186),
        (-63.582, 7.15, 1.90265),
        (19.33, 2.0, None),
        (-3775.827, 3.0, 1.6172),  # 15
        (-28.059, d16, None),
        (0.0, d17, None),  # 17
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
