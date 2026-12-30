"""Zoom lens, 9 elements, 7.8 to 39 mm, f/2.8 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.39  # no value depends on it

POSITIONS = {  # d3, d9, d14, d16
    1: (0.4, 21.21, 8.58, 1.91),
    2: (5.47, 16.14, 12.25, 0.9),
    3: (11.09, 10.52, 14.05, 1.92),
    4: (18.7, 2.91, 20.91, 2.91),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -5.6694e-05, -7.2664e-07, 2.7058e-09),
    10: (0.0, 3.3587e-05, 4.3865e-06, 3.1334e-07),
    11: (0.0, 0.00026575, 5.408e-06, 4.4132e-07),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (35.622, 1.0, 1.84666),  # 1
        (23.956, 3.22, 1.72916),
        (-4022.118, d3, None),
        (30.222, 0.8, 1.883),
        (8.008, 3.1, None),  # 5
        (-23.515, 0.8, 1.72916),
        (26.755, 0.4, None),
        (13.168, 2.29, 1.84666),
        (69.028, d9, None),
        (10.325, 2.81, 1.58913),  # 10
        (-29.732, 0.1, None),
        (5.751, 2.25, 1.497),
        (9.751, 1.0, 1.84666),
        (4.583, d14, None),
        (13.656, 2.5, 1.6968),  # 15
        (42.538, d16, None),
        (0.0, 1.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.8, None),  # 20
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
