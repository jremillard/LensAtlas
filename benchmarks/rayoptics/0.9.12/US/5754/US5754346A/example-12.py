"""Zoom lens, 9 elements, 1 to 12.4 mm, f/1.85 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d21
    1: (0.17, 4.69, 2.28, 0.926082),
    2: (3.37, 0.64, 1.29, 2.762145),
    3: (4.75, 0.26, 1.99, 1.062179),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.133355, -0.00735256, -0.000294738, -0.000209849, 5.67115e-05),
}  # fmt: skip


def rows(d6, d12, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (29.149, 0.26, 1.84666),  # 1
        (6.291, 0.24, None),
        (9.593, 0.79, 1.72),
        (-29.057, 0.04, None),
        (4.813, 0.82, 1.72),  # 5
        (62.318, d6, None),
        (8.941, 0.17, 1.7725),
        (1.557, 0.65, None),
        (-3.481, 0.15, 1.72),
        (1.884, 0.22, None),  # 10
        (2.39, 0.52, 1.84666),
        (11.855, d12, None),
        (0.0, 0.33, None),
        (5.509, 0.76, 1.58313),
        (-4.896, d15, None),  # 15
        (3.075, 0.17, 1.84666),
        (1.666, 0.04, None),
        (1.721, 0.83, 1.48749),
        (-3.168, 1.09, None),
        (0.0, 1.09, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
