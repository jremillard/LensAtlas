"""Zoom lens, 13 elements, 1 to 10 mm, f/2.8 to 3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d12, d16, d19, d24
    1: (0.2483, 3.6623, 1.2489, 0.8778, 0.4375699),
    2: (2.8246, 1.0861, 0.3979, 1.7288, 0.4377026),
    3: (3.4761, 0.4346, 0.9359, 1.1908, 0.4375656),
}

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, -0.004004, 0.003572),
    19: (0.0, 0.01426, 0.0007222),
}  # fmt: skip


def rows(d7, d12, d16, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (19.1262, 0.2631, 1.7552),  # 1
        (5.8205, 1.4715, 1.5168),
        (-25.8687, 0.0466, None),
        (4.9077, 0.9625, 1.5168),
        (29.1023, 0.0466, None),  # 5
        (4.7313, 0.5576, 1.5168),
        (9.0158, d7, None),
        (10.7508, 0.1863, 1.835),
        (1.3288, 0.5963, None),
        (-1.7138, 0.4656, 1.713),  # 10
        (1.989, 0.3633, 1.84666),
        (-24.4483, d12, None),
        (0.0, 0.3104, None),
        (2.3458, 0.5478, 1.58913),
        (-1.6063, 0.2794, 1.835),  # 15
        (-5.0428, d16, None),
        (3.1363, 0.1397, 1.834),
        (1.4096, 0.4939, 1.58913),
        (-4.0546, d19, None),
        (0.0, 0.1863, 1.62004),  # 20
        (0.9313, 0.6985, 1.62041),
        (0.0, 0.3, None),
        (0.0, 0.603, 1.5168),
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
