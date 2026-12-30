"""Zoom lens, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d19, d24
    1: (0.19, 4.08, 1.88, 1.26596),
    2: (3.2, 1.06, 0.94, 2.20353),
    3: (4.05, 0.21, 1.88, 1.266265),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-3.38534, 0.00060494, 0.000623574, -0.000745221, 0.000368847),
    22: (5.05725, 0.00786776, 0.00173954, -0.00176403, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (8.662, 0.25, 1.84666),  # 1
        (4.631, 1.0, 1.603112),
        (-438.91, 0.04, None),
        (4.598, 0.64, 1.712995),
        (14.935, d5, None),  # 5
        (12.015, 0.13, 1.772499),
        (1.196, 0.53, None),
        (-2.657, 0.11, 1.696797),
        (2.778, 0.18, None),
        (2.742, 0.3, 1.84666),  # 10
        (25.258, d11, None),
        (0.0, 0.21, None),
        (4.246, 0.8, 1.583126),
        (-2.073, 0.13, 1.834),
        (-3.846, 0.14, None),  # 15
        (0.0, 0.18, 1.523),
        (0.0, 0.66, 1.4165),
        (0.0, 0.18, 1.523),
        (0.0, d19, None),
        (2.538, 0.13, 1.805181),  # 20
        (1.433, 0.77, 1.583126),
        (-6.148, 0.54, None),
        (0.0, 0.8, 1.51633),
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
