"""Zoom lens, 4 elements, 39.48 to 57.97 mm, f/6 to 8.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (15.089, 10.61993),
    2: (12.503, 16.59828),
    3: (8.34, 30.72002),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.4344e-05, -6.7671e-07, 9.188e-08, -2.1076e-09),
    4: (0.0, 0.00011121, -2.5409e-06, 2.2953e-07, -5.552e-09),
    6: (0.0, -6.9582e-05, 7.0969e-07, -2.0378e-08, 1.2684e-10),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (-12.806, 1.0, 1.7666),  # 1
        (-33.276, 3.5, None),
        (19.634, 3.0, 1.492),
        (-13.396, d4, None),
        (41.429, 2.45, 1.492),  # 5
        (28.584, 8.29, None),
        (-9.639, 1.0, 1.834),
        (-14.839, d8, None),  # 8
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
