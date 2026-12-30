"""Zoom lens, 7 elements, 6.319 to 18.769 mm, f/3.38 to 6.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d10, d13
    1: (9.251, 3.962, 1.167),
    2: (3.116, 4.13, 3.494),
    3: (0.237, 3.859, 8.484),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.0005953, -2.9044e-05, 1.3306e-06, -1.3015e-07),
    9: (0.0, -0.0033861, 0.00037892, 3.7139e-05, 0.0),
    10: (0.0, 0.0023875, 0.00031323, 7.182e-05, -2.8424e-06),
    11: (-4.684, -0.001327, -9.3731e-05, 5.0609e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (57.73, 0.6, 1.83481),  # 1
        (4.622, 1.111, None),
        (8.641, 1.5, 1.80518),
        (39.11, d4, None),
        (0.0, 0.0, None),  # 5
        (3.458, 1.5, 1.52249),
        (-8.009, 0.55, 1.7847),
        (161.908, 0.216, None),
        (-8.729, 2.169, 1.58313),
        (-4.823, d10, None),  # 10
        (-7.616, 1.5, 1.80518),
        (-6.745, 0.8, 1.717),
        (29.092, d13, None),
        (0.0, 0.86, 1.53996),
        (0.0, 0.27, None),  # 15
        (0.0, 0.5, 1.51633),
        (0.0, 0.67, None),  # 17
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
