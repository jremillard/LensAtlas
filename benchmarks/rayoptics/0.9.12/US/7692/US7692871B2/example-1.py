"""Zoom lens, 13 elements, 5.2 to 102.33 mm, f/2.83 to 5.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d13, d21, d25, d27
    1: (0.8, 34.06, 7.58, 5.41, 3.483218),
    2: (28.76, 5.27, 9.0, 15.45, 3.48807),
    3: (38.9, 1.88, 38.72, 1.76, 3.491933),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0522482, -5.72674e-05, -7.74949e-07, 2.50837e-08, -6.91845e-10),
    23: (-0.438897, -4.42394e-06, 5.42763e-07, -2.0294e-08, 3.17791e-10),
}  # fmt: skip


def rows(d5, d13, d21, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (67.925, 1.9, 1.8061),  # 1
        (34.767, 5.93, 1.496999),
        (2219.771, 0.1, None),
        (33.644, 4.36, 1.603112),
        (125.629, d5, None),  # 5
        (49.42, 1.0, 1.882997),
        (8.897, 3.78, None),
        (65.877, 0.85, 1.882997),
        (16.096, 3.0, None),
        (-47.56, 0.75, 1.882997),  # 10
        (74.951, 0.1, None),
        (21.945, 2.31, 1.92286),
        (-223.123, d13, None),
        (0.0, 1.39, None),
        (10.419, 3.6, 1.743198),  # 15
        (35.52, 1.58, None),
        (16.696, 1.05, 1.8061),
        (9.948, 0.28, None),
        (15.912, 0.6, 2.0033),
        (6.8, 2.1, 1.693501),  # 20
        (-104.352, d21, None),
        (0.0, 0.0, None),
        (23.724, 2.85, 1.73077),
        (-14.113, 0.5, 1.717362),
        (129.973, d25, None),  # 25
        (0.0, 0.75, 1.51633),
        (0.0, d27, None),  # 27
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
