"""Zoom lens, 11 elements, 1 to 9.53 mm, f/1.4 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d15, d22
    1: (0.15, 3.49, 1.03, 0.8791641),
    2: (1.69, 1.95, 0.52, 1.398783),
    3: (3.23, 0.41, 1.02, 0.9319963),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -0.0152936, 0.000543699, -0.000140802),
}  # fmt: skip


def rows(d5, d11, d15, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (6.2547, 0.1967, 1.80518),  # 1
        (3.5759, 1.082, 1.60311),
        (-30.3231, 0.0328, None),
        (2.9832, 0.4426, 1.56384),
        (5.0666, d5, None),  # 5
        (4.0415, 0.1311, 1.7725),
        (1.1823, 0.5492, None),
        (-2.0326, 0.1311, 1.7725),
        (2.0326, 0.1967, None),
        (2.5979, 0.2787, 1.84666),  # 10
        (300.3997, d11, None),
        (0.0, 0.3279, None),
        (2.8881, 0.7705, 1.58313),
        (-3.2787, 0.1639, 1.713),
        (-6.1181, d15, None),  # 15
        (4.2912, 0.1311, 1.84666),
        (1.806, 0.7869, 1.48749),
        (-3.562, 0.0246, None),
        (3.195, 0.3279, 1.48749),
        (9.8816, 0.9836, None),  # 20
        (0.0, 0.6557, 1.51633),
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
