"""Zoom lens, 8 elements, 36 to 101.8 mm, f/4.1 to 7.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (2.5, 13.959, 7.052192),
    2: (9.459, 7.398, 22.30677),
    3: (18.05, 2.2, 42.962391),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 2.2665e-06, 2.5102e-08, -2.6805e-10, 1.6445e-12, -3.5303e-15),
    5: (0.0, -8.7677e-06, -1.3098e-07, -1.61e-08, 3.2927e-10, 2.1321e-12),
    6: (0.0, 0.00015423, 1.0231e-06, 4.1976e-08, 1.386e-10, 3.7871e-13),
    12: (0.0, 2.833e-05, -1.1118e-07, 5.5252e-09, -1.07774e-10, 6.3446e-13),
    14: (0.0, 5.6916e-05, -3.747e-07, 6.7325e-09, -3.1371e-11, 4.2714e-13),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (44.87, 1.4, 1.84666),  # 1
        (34.737, 0.6, None),
        (19.028, 4.8, 1.4931),
        (91.606, d4, None),
        (103.63, 1.55, 1.72),  # 5
        (9.129, 0.5, None),
        (9.393, 1.85, 1.67339),
        (14.341, 2.65, None),
        (23.905, 1.4, 1.8335),
        (16.949, 4.8, 1.51728),  # 10
        (-10.563, d11, None),
        (-44.349, 3.8, 1.84666),
        (-29.212, 3.45, None),
        (-11.195, 1.4, 1.6968),
        (-174.89, d15, None),  # 15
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
