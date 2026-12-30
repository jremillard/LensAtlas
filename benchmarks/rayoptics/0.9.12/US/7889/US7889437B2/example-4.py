"""Zoom lens, 13 elements, 1 to 17 mm, f/2.87 to 5.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d14, d21, d24, d26
    1: (0.17, 3.93, 1.42, 1.14, 1.44, 0.344619),
    2: (5.66, 0.42, 0.23, 2.16, 2.93, 0.340881),
    3: (6.57, 0.28, 0.23, 5.96, 0.54, 0.322461),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.128224, -0.0120097, 0.00231091, -0.00860297, 0.00531285),
}  # fmt: skip


def rows(d5, d13, d14, d21, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (13.891, 0.33, 1.8061),  # 1
        (5.854, 1.03, 1.496999),
        (232.443, 0.03, None),
        (6.68, 0.76, 1.729157),
        (49.49, d5, None),  # 5
        (12.5, 0.18, 1.882997),
        (1.81, 0.44, None),
        (5.862, 0.15, 1.882997),
        (1.872, 0.59, None),
        (-4.349, 0.14, 1.8061),  # 10
        (51.393, 0.02, None),
        (4.005, 0.33, 1.92286),
        (-13.683, d13, None),
        (0.0, d14, None),
        (1.874, 0.62, 1.583126),  # 15
        (144.162, 0.52, None),
        (9.133, 0.21, 1.595509),
        (2.049, 0.04, None),
        (3.024, 0.14, 2.0033),
        (1.319, 0.39, 1.712995),  # 20
        (-9.408, d21, None),
        (3.978, 0.41, 1.772499),
        (-4.003, 0.1, 1.834),
        (25.603, d24, None),
        (0.0, 0.14, 1.51633),  # 25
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
