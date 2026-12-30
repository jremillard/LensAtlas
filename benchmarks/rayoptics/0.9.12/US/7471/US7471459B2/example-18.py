"""Zoom lens, 6 elements, 6.57 to 18.98 mm, f/3.45 to 5.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (12.0, 3.43, 6.14),
    2: (3.86, 3.42, 10.68),
    3: (0.75, 3.98, 15.63),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.149, 0.00124435, -1.98574e-05, 3.59908e-06, -1.88547e-07, 4.156e-09),
    6: (-0.865, 0.00108744, 4.80167e-06, 4.78886e-06, -2.7171e-07, 0.0),
    9: (-0.991, 0.00435654, 0.000114301, 0.000101025, -5.58436e-06, 0.0),
    10: (0.0, -0.000255757, 1.69488e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (24.92, 0.5, 1.80495),  # 1
        (4.37, 1.57, None),
        (6.67, 1.62, 2.00069),
        (10.33, d4, None),
        (0.0, -0.35, None),  # 5
        (4.62, 2.21, 1.8061),
        (50.0, 0.54, 1.84666),
        (4.6, 1.69, 1.51553),
        (11.68, d9, None),
        (11.34, 1.0, 1.53113),  # 10
        (74.73, d11, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.4, None),  # 13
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
