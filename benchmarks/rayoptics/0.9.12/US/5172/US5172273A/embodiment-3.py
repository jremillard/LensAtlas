"""Zoom lens, 15 elements, 24.8 to 78 mm, f/4.6 to 7.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d24, d29
    1: (0.98, 7.172, 14.898, 9.871941),
    2: (8.46, 4.527, 6.006, 36.604347),
    3: (18.0, 0.353, 0.738, 74.05517),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -3.3861e-07, -1.434e-09, -1.872e-12, -1.0144e-14),
    14: (0.0, 3.3955e-06, 1.0323e-08, -1.4099e-09, 1.1055e-11),
    27: (0.0, 6.395e-06, -3.989e-08, 2.6623e-10, -7.1277e-13),
}  # fmt: skip


def rows(d6, d15, d24, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (83.696, 1.85, 1.834),  # 1
        (24.97, 7.627, None),
        (7327.97, 4.452, 1.5927),
        (-81.98, 14.033, None),
        (72.0, 5.85, 1.603),  # 5
        (-42.852, d6, None),
        (-29.2728, 1.45, 1.83481),
        (18.566, 0.5394, None),
        (21.865, 4.25, 1.80518),
        (-88.367, 0.946, None),  # 10
        (-76.878, 1.7, 1.83481),
        (559.785, 3.3558, None),
        (47.763, 2.2, 1.65128),
        (-38.0844, 0.363, None),
        (0.0, d15, None),  # 15
        (-70.046, 1.25, 1.834),
        (23.879, 4.85, 1.50743),
        (-20.675, 0.1, None),
        (-1305.79, 3.25, 1.81554),
        (-25.372, 0.9606, None),  # 20
        (-17.123, 1.25, 1.7847),
        (-127.063, 0.1, None),
        (205.755, 5.5, 1.603),
        (-20.936, d24, None),
        (-66.813, 4.15, 1.84666),  # 25
        (-25.619, 1.8096, None),
        (-21.4414, 1.85, 1.81554),
        (23.573, 3.25, 1.80207),
        (45.16, d29, None),  # 29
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
