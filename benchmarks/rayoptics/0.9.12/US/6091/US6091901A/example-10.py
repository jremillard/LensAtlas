"""Zoom lens, 8 elements, 31.31 to 147.44 mm, f/4.6 to 13.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14, d16
    1: (2.71, 3.0, 15.37, 6.003612),
    2: (29.31, 16.18, 2.19, 64.504298),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (6.7485, -0.00011049, -2.4484e-06, 1.1253e-07, -2.9118e-09),
    14: (0.0, 5.9814e-05, -1.6442e-08, 2.2143e-09, 7.2657e-11),
    16: (0.0, -6.3878e-05, 2.0627e-07, -8.3079e-10, 1.1561e-12),
}  # fmt: skip


def rows(d4, d10, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (155.142, 1.2, 1.6968),  # 1
        (21.156, 0.58, None),
        (21.484, 2.91, 1.62868),
        (-452.874, d4, None),
        (-87.738, 1.0, 1.87844),  # 5
        (30.234, 2.11, 1.847),
        (998.04, 0.2, None),
        (19.278, 2.01, 1.7204),
        (113.181, 0.62, None),
        (0.0, d10, None),  # 10
        (-41.818, 1.0, 1.85805),
        (50.303, 1.1, None),
        (38.884, 7.27, 1.487),
        (-9.963, d14, None),
        (-13.434, 1.75, 1.697),  # 15
        (122.667, d16, None),  # 16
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
print(json.dumps(out))
