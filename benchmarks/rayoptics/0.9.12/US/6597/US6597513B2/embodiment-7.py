"""Zoom lens, 7 elements, 8 to 31 mm, f/2.4 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.4  # no value depends on it

POSITIONS = {  # d6, d12, d14, d16
    1: (22.03, 5.21, 4.62, -0.004988),
    2: (6.56, 16.24, 3.63, -0.028381),
    3: (1.3, 28.87, 2.49, -0.053811),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00019897, -1.1901e-06, 0.0),
    9: (0.0, 0.00015702, 0.0, 0.0),
    13: (0.0, 0.00020655, -3.8057e-06, 8.0815e-09),
    14: (0.0, 0.0003, -5e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (22.97, 0.9, 1.883),  # 1
        (9.288, 2.75, None),
        (-37.731, 0.9, 1.834),
        (37.731, 0.96, None),
        (18.441, 2.1, 1.84666),  # 5
        (0.0, d6, None),
        (0.0, 0.7, None),
        (9.226, 2.82, 1.58913),
        (-23.379, 0.27, None),
        (21.896, 2.95, 1.804),  # 10
        (-9.473, 2.18, 1.6727),
        (5.443, d12, None),
        (59.247, 2.6, 1.58913),
        (-18.257, d14, None),
        (0.0, 2.7, 1.51633),  # 15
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
