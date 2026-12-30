"""Zoom lens, 6 elements, 8.16 to 23.519 mm, f/2.8 to 5.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (18.94, 8.4, 4.07),
    2: (8.85, 12.43, 4.79),
    3: (2.66, 24.75, 3.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.629, -3.38899e-05, 3.12452e-06, -1.21401e-07, 1.36173e-09),
    6: (0.0, -0.000378307, -8.54823e-06, -3.2615e-07, -1.05875e-08),
    7: (0.0, -5.94059e-05, -8.00131e-06, -2.99719e-07, -4.82349e-09),
    12: (0.0, 8.69257e-05, -2.8413e-06, 4.77586e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (318.32, 1.2, 1.76802),  # 1
        (6.577, 1.82, None),
        (11.349, 2.42, 2.082),
        (25.614, d4, None),
        (0.0, 0.2, None),  # 5
        (9.567, 2.4, 1.58313),
        (-24.132, 0.1, None),
        (12.907, 2.31, 1.7725),
        (-8.977, 0.7, 1.64769),
        (5.412, d10, None),  # 10
        (15.888, 1.74, 1.58313),
        (-94.482, d12, None),
        (0.0, 0.86, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, 0.43, None),  # 16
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
