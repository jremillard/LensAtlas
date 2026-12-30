"""Zoom lens, 10 elements, 5.224 to 29.02 mm, f/2.8 to 3.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d11, d14, d19
    1: (1.0, 34.18, 5.0, 17.723402),
    2: (18.08, 14.64, 3.0, 22.180288),
    3: (24.91, 1.0, 1.0, 30.986833),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 3.71324e-05, -2.32397e-07, 9.85797e-10, -1.04597e-11),
    16: (0.0, 3.0499e-05, 1.09847e-07, -2.67489e-09, 1.96027e-11),
}  # fmt: skip


def rows(d5, d11, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (297.91, 3.01, 1.80518),  # 1
        (44.453, 9.5, 1.60311),
        (-182.657, 0.1, None),
        (41.612, 5.0, 1.834),
        (118.739, d5, None),  # 5
        (63.376, 1.5, 1.7725),
        (10.103, 7.5, None),
        (-19.873, 1.01, 1.816),
        (17.799, 0.3, None),
        (19.395, 4.5, 1.84666),  # 10
        (-40.342, d11, None),
        (0.0, 2.0, None),
        (-11.264, 1.0, 1.84666),
        (-16.205, d14, None),
        (45.26, 5.0, 1.7725),  # 15
        (-24.181, 10.28, None),
        (34.489, 1.0, 1.84666),
        (12.743, 5.0, 1.60311),
        (-28.173, d19, None),  # 19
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
