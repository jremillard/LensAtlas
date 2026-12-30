"""Zoom lens, 11 elements, 6.78 to 64 mm, f/2.8 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.34  # no value depends on it

POSITIONS = {  # d6, d12, d20, d22, d26
    1: (1.3689, 20.74528, 6.62965, 1.44574, 2.711583),
    2: (25.19752, 5.28682, 10.39618, 4.94473, 2.711226),
    3: (29.72851, 0.82364, 21.82119, 0.73813, 2.710621),
}

ASPHERES = {  # surface: K, A6, A8
    8: (-0.0503, 3.7543e-07, 6.1721e-10),
    14: (-2.5496, -3.7369e-07, 0.0),
}  # fmt: skip


def rows(d6, d12, d20, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (78.3046, 1.2, 1.94595),  # 1
        (39.4002, 0.6, None),
        (37.6247, 3.6, 1.433852),
        (-129.9339, 0.1, None),
        (40.4267, 2.5, 1.79504),  # 5
        (222.2431, d6, None),
        (300.6396, 1.0, 1.76684),
        (6.7469, 2.5, None),
        (-15.8263, 1.0, 1.816),
        (148.8853, 0.3, None),  # 10
        (17.4512, 2.0, 1.808095),
        (-72.2994, d12, None),
        (0.0, 0.5, None),
        (13.2112, 2.1, 1.58313),
        (-23.8964, 0.1, None),  # 15
        (5.7501, 2.8, 1.49782),
        (33.7455, 1.0, 1.85026),
        (5.0095, 1.1, None),
        (-199.5773, 1.7, 1.49782),
        (-16.5396, d20, None),  # 20
        (11.8839, 1.7, 1.49782),
        (36.0583, d22, None),
        (0.0, 1.65, 1.51633),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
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
