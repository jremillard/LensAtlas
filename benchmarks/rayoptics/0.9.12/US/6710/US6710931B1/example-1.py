"""Zoom projection lens, 10 elements, 28.9 to 86.9 mm, f/3.85 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d15, d19
    1: (34.63, 2.02, 14.07, 39.315951),
    2: (12.75, 7.12, 8.97, 12.98),
    3: (1.1, 12.75, 3.34, 36.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 1.85409e-05, 1.98751e-08, 4.89571e-10, -3.02884e-12),
}  # fmt: skip


def rows(d6, d11, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (40.02, 1.8, 1.622992),  # 1
        (18.658, 9.38, None),
        (-87.765, 1.6, 1.603112),
        (40.889, 0.15, None),
        (28.885, 2.7, 1.84666),  # 5
        (52.234, d6, None),
        (53.877, 1.95, 1.670029),
        (-202.578, 0.15, None),
        (26.488, 1.0, 1.84666),
        (15.343, 5.16, 1.603112),  # 10
        (-108.654, d11, None),
        (0.0, 1.62, None),
        (-65.732, 0.8, 1.647689),
        (13.285, 2.77, 1.761821),
        (42.673, d15, None),  # 15
        (-126.063, 1.0, 1.58306),
        (-390.038, 0.34, None),
        (-175.779, 2.32, 1.51633),
        (-30.398, d19, None),  # 19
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
