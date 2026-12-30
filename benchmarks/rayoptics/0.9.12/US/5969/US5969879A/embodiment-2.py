"""Zoom lens, 10 elements, 9.99 to 30.01 mm, f/2.67 to 2.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d10, d15, d18, d20
    1: (4.056, 15.578, 8.082, 5.644, 5.0),
    2: (12.052, 7.581, 6.377, 7.326, 5.0),
    3: (15.924, 3.71, 6.534, 7.137, 5.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-7.514932, 2.71327e-05, -1.22756e-06, 6.80569e-08, -1.19203e-09),
}  # fmt: skip


def rows(d5, d10, d15, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (61.244, 1.0, 1.847),  # 1
        (28.436, 5.03, 1.774),
        (409.333, 0.1, None),
        (22.304, 3.48, 1.639),
        (52.809, d5, None),  # 5
        (57.073, 0.8, 1.806),
        (6.846, 4.04, None),
        (-29.875, 0.8, 1.518),
        (8.127, 2.0, 1.847),
        (35.711, d10, None),  # 10
        (0.0, 1.0, None),
        (20.212, 2.2, 1.774),
        (-12.433, 0.3, None),
        (-10.753, 0.8, 1.728),
        (-53.237, d15, None),  # 15
        (19.408, 0.8, 1.847),
        (10.033, 2.12, 1.589),
        (-24.725, d18, None),
        (0.0, 5.0, 1.517),
        (0.0, d20, None),  # 20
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
