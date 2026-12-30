"""Zoom lens, 12 elements, 1 to 22.3 mm, f/1.65 to 3.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d18, d21, d23
    1: (0.17, 5.95, 2.85, 0.73, 0.9603415),
    2: (4.79, 1.33, 1.17, 2.42, 0.9484405),
    3: (5.67, 0.45, 3.27, 0.32, 0.9357132),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (-2.95062, 0.0277965, -0.00426812, -0.00035454, 0.00102158, -0.000332079),
    16: (-16.1171, 0.00417705, -0.00213701, 0.00219892, -0.000875276, 2.08033e-05),
}  # fmt: skip


def rows(d5, d13, d18, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (11.212, 0.32, 1.84666),  # 1
        (6.058, 1.22, 1.603112),
        (-82.529, 0.05, None),
        (5.587, 0.68, 1.696797),
        (14.317, d5, None),  # 5
        (7.675, 0.2, 1.834),
        (1.241, 0.66, None),
        (-4.048, 0.17, 1.834807),
        (6.949, 0.07, None),
        (2.501, 0.67, 1.84666),  # 10
        (-3.408, 0.04, None),
        (-2.782, 0.17, 1.804),
        (6.6, d13, None),
        (0.0, 0.15, None),
        (2.129, 1.05, 1.583126),  # 15
        (-6.481, 0.05, None),
        (3.123, 0.2, 1.84666),
        (1.807, d18, None),
        (3.092, 0.68, 1.51633),
        (-2.037, 0.17, 1.805181),  # 20
        (-3.768, d21, None),
        (0.0, 0.81, 1.51633),
        (0.0, d23, None),  # 23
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
