"""Projection zoom lens, 16 elements, 21.3 to 31.95 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d11, d13, d15, d16, d19, d22, d27
    1: (11.352, 5.397, 57.156, 4.292, 1.0, 17.696, 2.0, 4.417, 2.54),
    2: (11.352, 5.397, 10.0, 24.529, 16.821, 1.5, 6.332, 6.226, 23.691),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 8.9547e-06, -6.9875e-09, 9.7423e-12, -6.5271e-15, 4.1138e-18),
    3: (0.0, -8.1377e-06, 1.057e-09, 8.1343e-12, -3.3387e-14, 3.2109e-17),
}  # fmt: skip


def rows(d6, d8, d11, d13, d15, d16, d19, d22, d27):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (116.095, 3.5, 1.651),  # 1
        (47.693, 4.96, None),
        (41.26, 3.0, 1.7725),
        (24.49, 10.82, None),
        (-46.081, 2.0, 1.497),  # 5
        (62.271, d6, None),
        (-230.163, 1.8, 1.744),
        (416.921, d8, None),
        (124.309, 2.0, 1.92286),
        (61.389, 8.71, 1.72047),  # 10
        (-62.631, d11, None),
        (64.34, 4.47, 1.48749),
        (321.713, d13, None),
        (82.853, 4.0, 1.8081),
        (-11000.0, d15, None),  # 15
        (0.0, d16, None),
        (-2886.335, 5.0, 1.51633),
        (-28.651, 1.3, 1.90366),
        (-43.676, d19, None),
        (-456.978, 1.2, 1.90366),  # 20
        (25.767, 6.3, 1.51633),
        (-91.896, d22, None),
        (-25.866, 1.3, 1.90366),
        (76.16, 7.0, 1.53775),
        (-40.178, 1.0, None),  # 25
        (218.94, 10.8, 1.497),
        (-32.948, d27, None),
        (94.252, 5.0, 1.92286),
        (-714.256, 3.4, None),
        (0.0, 36.0, 1.51633),  # 30
        (0.0, 2.0, None),
        (0.0, 18.0, 1.80518),
        (0.0, 13.18, None),  # 33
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
print(json.dumps(out))
