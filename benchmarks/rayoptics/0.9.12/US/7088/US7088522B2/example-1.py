"""Zoom lens, 11 elements, 6.18 to 71.6 mm, f/2.88 to 3.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d11, d12, d19, d22, d24
    1: (0.8, 26.12, 9.2, 4.75, 2.3, 8.429284),
    2: (24.62, 7.57, 1.849, 4.27, 7.06, 8.425931),
    3: (32.13, 2.33, 1.402, 10.19, 0.73, 8.425984),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (0.0461172, -9.39953e-05, 3.98419e-05, -9.24552e-05, 2.7847e-05, -3.75811e-06, 9.7451e-08, 0.0, 2.20007e-09),
}  # fmt: skip


def rows(d5, d11, d12, d19, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (61.271, 1.4, 1.84666),  # 1
        (35.239, 4.15, 1.496999),
        (-727.318, 0.2, None),
        (32.37, 2.96, 1.772499),
        (87.455, d5, None),  # 5
        (41.747, 0.9, 1.834),
        (8.157, 4.28, None),
        (-31.353, 0.65, 1.603112),
        (20.99, 0.8, None),
        (15.447, 2.0, 1.92286),  # 10
        (40.804, d11, None),
        (0.0, d12, None),
        (10.31, 2.7, 1.583126),
        (-113.723, 2.3, None),
        (13.851, 0.7, 1.84666),  # 15
        (8.337, 0.8, None),
        (30.907, 1.6, 1.48749),
        (87.748, 1.16, None),
        (0.0, d19, None),
        (21.29, 2.4, 1.696797),  # 20
        (-17.369, 0.6, 1.84666),
        (-53.522, d22, None),
        (0.0, 2.2, 1.51633),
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
