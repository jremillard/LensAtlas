"""Zoom lens, 6 elements, 39.299 to 110.99 mm, f/4.76 to 10.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12
    1: (13.84, 9.2),
    2: (5.4, 36.17),
    3: (1.31, 73.17),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (8.738, 5.85022e-05, 3.29986e-07, 1.34418e-08, -3.1995e-10, 4.33013e-12),
    8: (-12.046, -3.71916e-05, -9.91111e-08, -8.1092e-09, 9.65865e-11, -7.35132e-13),
}  # fmt: skip


def rows(d6, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (104.803, 1.45, 1.6935),  # 1
        (34.457, 3.97, None),
        (45.826, 1.7, 1.69895),
        (19.401, 8.44, 1.51633),
        (-13.516, 1.0, None),  # 5
        (0.0, d6, None),
        (-117.332, 1.74, 1.63246),
        (55.62, 1.25, None),
        (29.778, 3.6, 1.53172),
        (-36.624, 4.39, None),  # 10
        (-11.525, 1.58, 1.72916),
        (-131.72, d12, None),  # 12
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
