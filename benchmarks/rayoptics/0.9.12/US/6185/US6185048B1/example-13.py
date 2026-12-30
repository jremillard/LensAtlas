"""Zoom lens, 9 elements, 6.613 to 18.999 mm, f/2.64 to 3.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d7, d8, d13, d17
    1: (1.0, 13.73, 8.03, 2.38, 6.474711),
    2: (8.49, 6.24, 5.46, 3.71, 7.708201),
    3: (13.22, 1.5, 1.3, 5.53, 10.078129),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, -0.000244569, 1.63587e-06, -2.541e-07, 1.25155e-08, -2.30862e-10),
}  # fmt: skip


def rows(d2, d7, d8, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (27.567, 4.4, 1.48749),  # 1
        (0.0, d2, None),
        (34.61, 1.0, 1.84666),
        (7.611, 4.17, None),
        (-26.015, 0.95, 1.48749),  # 5
        (9.781, 3.36, 1.84666),
        (77.491, d7, None),
        (0.0, d8, None),
        (9.059, 3.46, 1.58913),
        (-28.867, 0.2, None),  # 10
        (13.765, 3.12, 1.7725),
        (81.243, 0.9, 1.84666),
        (6.376, d13, None),
        (16.883, 2.54, 1.804),
        (-22.639, 0.9, None),  # 15
        (-13.83, 1.0, 1.84666),
        (-20.854, d17, None),  # 17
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
