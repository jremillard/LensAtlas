"""Zoom lens for a digital still camera, 5.298-15.932 mm, f/2.66-4.7, table 23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d14, d17, d19
    1: (18.418, 3.959, 0.985, 2.534689),
    2: (7.232, 8.99, 0.985, 2.534139),
    3: (0.8, 17.69, 0.985, 2.532707),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.277751, -0.00030324, -6.90554e-06, 1.54388e-07, -6.46978e-09),
    8: (-0.159505, -7.09646e-05, 2.70978e-06, -4.13914e-07, 1.78588e-08),
    13: (0.0, -0.000317391, -1.28932e-05, 4.70645e-08, -1.08728e-09),
}  # fmt: skip


def rows(d6, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (17.499, 1.27, 1.7725),  # 1
        (6.218, 2.503, None),
        (30.438, 1.15, 1.60602),
        (9.764, 2.69, None),
        (14.544, 2.146, 1.74077),  # 5
        (49.311, d6, None),
        (0.0, 1.5, None),
        (9.532, 2.24, 1.66549),
        (-683.506, 1.475, None),
        (8.561, 2.2, 1.6968),  # 10
        (79.56, 0.98, 1.80518),
        (5.817, 1.016, None),
        (40.428, 2.0, 1.60602),
        (-37.348, d14, None),
        (29.084, 0.6, 1.69895),  # 15
        (14.481, 1.9, 1.6968),
        (-38.926, d17, None),
        (0.0, 2.22, 1.5168),
        (0.0, d19, None),  # 19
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
