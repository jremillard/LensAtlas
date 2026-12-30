"""Zoom lens, 9 elements, 4.74 to 21.591 mm, f/3.32 to 4.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d9, d10, d15, d17, d19
    1: (0.6, 7.051, 3.043, 2.0, 3.484, 0.800389),
    2: (6.655, 4.217, 1.054, 7.725, 2.583, 0.7996344),
    3: (15.68, 1.2, 1.0, 10.995, 2.382, 0.8004232),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.0002424, -2.92208e-06, 9.4021e-09, -4.16456e-11),
    9: (0.0, -0.000516761, 1.81605e-06, -1.01642e-06, -1.75699e-08),
    11: (0.0, -0.00108496, -2.17192e-05, 5.79037e-06, -5.25493e-07),
    12: (0.0, 0.000485474, -4.4946e-05, 8.98429e-06, -5.68154e-07),
    16: (0.0, -5.46424e-05, 1.80637e-05, -9.17793e-07, 2.09899e-08),
}  # fmt: skip


def rows(d4, d9, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (23.33, 1.0, 1.84666),  # 1
        (15.002, 0.26, None),
        (15.442, 3.47, 1.7725),
        (135.649, d4, None),
        (91.446, 0.84, 1.83481),  # 5
        (4.439, 1.77, None),
        (15.704, 2.67, 1.74077),
        (-6.205, 0.74, 1.83481),
        (632.018, d9, None),
        (0.0, d10, None),  # 10
        (8.333, 2.78, 1.58913),
        (-8.607, 0.1, None),
        (15.588, 2.42, 1.83481),
        (-4.691, 0.8, 1.69895),
        (4.498, d15, None),  # 15
        (12.5, 2.21, 1.5434),
        (-34.711, d17, None),
        (0.0, 0.9, 1.5168),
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
