"""Zoom lens, 7 elements, 18.72 to 53.14 mm, f/3.47 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.94  # no value depends on it

POSITIONS = {  # d6, d15, d16
    1: (35.51, 0.0, 35.513206),
    2: (13.16, 5.35, 43.87498),
    3: (1.6, 13.2, 56.15333),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -2.30054e-05, -1.07741e-07, 1.85961e-10, -2.83514e-12),
}  # fmt: skip


def rows(d6, d15, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (33.339, 1.5, 1.622992),  # 1
        (16.771, 6.42, None),
        (114.339, 2.1, 1.62),
        (15.296, 5.49, None),
        (23.448, 3.2, 1.72825),  # 5
        (55.585, d6, None),
        (27.384, 2.3, 1.570989),
        (-550.424, 1.09, None),
        (0.0, 2.5, None),
        (21.586, 3.6, 1.570989),  # 10
        (-48.319, 0.27, None),
        (-32.365, 8.46, 1.740769),
        (18.054, 0.74, None),
        (58.094, 2.7, 1.581439),
        (-23.519, d15, None),  # 15
        (0.0, d16, None),  # 16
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
