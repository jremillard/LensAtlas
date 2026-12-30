"""Zoom projection lens, 15 elements, 21.8 to 31.96 mm, f/1.85 to 2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9, d11, d17, d25, d31
    1: (3.4, 31.87, 25.31, 1.92, 0.7, 4.911072),
    2: (3.4, 20.11, 23.4, 7.61, 8.68, 4.908102),
    3: (3.4, 7.35, 14.29, 22.16, 16.0, 4.931756),
    4: (4.27, 31.01, 25.31, 1.92, 0.7, 4.909738),
    5: (2.5, 32.78, 25.31, 1.92, 0.7, 4.906068),
    6: (4.27, 6.48, 14.29, 22.16, 16.0, 4.933939),
    7: (2.5, 8.25, 14.29, 22.16, 16.0, 4.926069),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.994e-05, -8.53e-08, 2.529e-10, -3.394e-13, 1.099e-16),
    4: (0.0, 2.05e-05, -9.984e-08, 1.809e-10, -1.919e-14, -8.454e-16),
}  # fmt: skip


def rows(d7, d9, d11, d17, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (40.139, 2.0, 1.805),  # 1
        (20.639, 6.23, None),
        (70.343, 3.2, 1.529),
        (27.417, 12.41, None),
        (-24.445, 1.7, 1.487),  # 5
        (320.652, 5.45, 1.8),
        (-46.628, d7, None),
        (-47.281, 2.85, 1.834),
        (-40.415, d9, None),
        (52.358, 5.2, 1.834),  # 10
        (-669.376, d11, None),
        (169.454, 4.8, 1.487),
        (-27.165, 1.2, 1.806),
        (-173.752, 1.94, None),
        (-44.559, 2.65, 1.805),  # 15
        (-32.271, 0.5, None),
        (0.0, d17, None),
        (-81.13, 1.2, 1.8),
        (22.436, 7.3, 1.589),
        (-34.006, 1.8, None),  # 20
        (-22.432, 1.3, 1.8),
        (66.267, 6.1, 1.487),
        (-38.768, 1.22, None),
        (143.991, 8.9, 1.496),
        (-30.799, d25, None),  # 25
        (84.252, 3.85, 1.805),
        (-290.436, 1.3, None),
        (0.0, 34.6, 1.516),
        (0.0, 4.0, None),
        (0.0, 21.0, 1.805),  # 30
        (0.0, d31, None),  # 31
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
