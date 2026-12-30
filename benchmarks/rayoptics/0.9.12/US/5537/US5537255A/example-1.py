"""Zoom lens, 12 elements, 1 to 10 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d25
    1: (0.17, 5.22, 3.66, 0.77, 0.801351),
    2: (3.13, 2.26, 2.52, 1.91, 0.803071),
    3: (5.1, 0.29, 3.66, 0.77, 0.8031505),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.469, 0.0001348, 0.0001148, 1.867e-06, -1.461e-05),
}  # fmt: skip


def rows(d5, d10, d15, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (16.594, 0.365, 1.80518),  # 1
        (6.828, 1.692, 1.60311),
        (-28.839, 0.038, None),
        (6.378, 0.826, 1.713),
        (19.459, d5, None),  # 5
        (9.036, 0.173, 1.83481),
        (1.999, 0.979, None),
        (-2.548, 0.173, 1.6968),
        (2.548, 0.567, 1.84666),
        (-66.371, d10, None),  # 10
        (15.654, 0.134, 1.60311),
        (2.615, 1.202, None),
        (0.0, 0.288, None),
        (6.995, 1.038, 1.60342),
        (-7.386, d15, None),  # 15
        (18.068, 0.653, 1.51633),
        (-7.391, 0.028, None),
        (9.398, 0.173, 1.80518),
        (3.107, 1.153, 1.48749),
        (-6.861, d20, None),  # 20
        (4.171, 0.5, 1.48749),
        (9.997, 0.769, None),
        (0.0, 0.48, 1.51633),
        (0.0, 3.846, 1.60342),
        (0.0, d25, None),  # 25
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
