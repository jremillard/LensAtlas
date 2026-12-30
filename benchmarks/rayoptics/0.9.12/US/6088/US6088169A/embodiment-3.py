"""Zoom lens, 5 elements, 2.9 to 5.899 mm, f/2.9 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.14  # no value depends on it

POSITIONS = {  # d2, d4, d6, d11
    1: (9.4185, 1.05, 1.275, 0.539133),
    2: (6.366, 3.5349, 1.8426, 0.539003),
    3: (4.5862, 3.2677, 3.8896, 0.538579),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.824371, 0.0068044, -0.0026708, 0.00090732, -0.00011809),
    4: (-6.91576, 0.0012531, 1.7286e-05, 1.584e-06, -8.8285e-08),
}  # fmt: skip


def rows(d2, d4, d6, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (19.1519, 1.1, 1.58364),  # 1
        (2.6329, d2, None),
        (5.5044, 2.25, 1.49023),
        (-8.403, d4, None),
        (20.5805, 1.65, 1.49023),  # 5
        (-22.7535, d6, None),
        (22.7163, 1.0, 1.84667),
        (2.4592, 3.0, 1.713),
        (-14.9159, 2.0, None),
        (0.0, 0.55, 1.51633),  # 10
        (0.0, d11, None),  # 11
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
