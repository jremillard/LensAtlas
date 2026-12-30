"""Zoom lens, 6 elements, 8 to 22.2 mm, f/2.7 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (18.85, 6.25, 4.77, 0.01632),
    2: (8.5, 12.68, 4.13, 0.019917),
    3: (2.56, 21.95, 3.2, 0.035292),
}

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.00010127, -7.7813e-08),
    6: (0.0, -0.00023242, -1.6565e-06),
    7: (0.0, 0.00015153, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (1863.387, 1.0, 1.6935),  # 1
        (8.149, 3.9, None),
        (13.31, 1.74, 1.84666),
        (22.638, d4, None),
        (0.0, 1.0, None),  # 5
        (7.991, 2.89, 1.58913),
        (-22.555, 0.1, None),
        (12.731, 2.3, 1.804),
        (-95.755, 1.0, 1.74077),
        (5.115, d10, None),  # 10
        (29.496, 2.0, 1.6935),
        (-43.754, d12, None),
        (0.0, 2.7, 1.51633),
        (0.0, d14, None),  # 14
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
