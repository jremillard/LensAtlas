"""Zoom lens, 10 elements, 1 to 12.5 mm, f/1.85 to 2.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d22
    1: (0.17, 4.81, 1.9, 0.890779),
    2: (3.3, 1.3, 0.8, 2.378998),
    3: (4.65, 0.35, 1.47, 1.320883),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (5.656e-05, -0.007386, -0.000161, 8.074e-05, -2.159e-05),
}  # fmt: skip


def rows(d6, d12, d15, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (13.374, 0.26, 1.84666),  # 1
        (5.879, 0.22, None),
        (8.135, 0.77, 1.6968),
        (-328.115, 0.04, None),
        (4.654, 0.84, 1.6968),  # 5
        (32.761, d6, None),
        (14.348, 0.17, 1.7725),
        (1.274, 0.64, None),
        (-4.19, 0.15, 1.72),
        (2.642, 0.24, None),  # 10
        (2.735, 0.52, 1.84666),
        (12.897, d12, None),
        (0.0, 0.33, None),
        (4.805, 0.76, 1.58313),
        (-5.572, d15, None),  # 15
        (5.229, 0.17, 1.84666),
        (2.186, 0.74, 1.51633),
        (-5.525, 0.22, None),
        (39.747, 0.41, 1.48749),
        (-6.422, 1.09, None),  # 20
        (0.0, 1.09, 1.51633),
        (0.0, d22, None),  # 22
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
