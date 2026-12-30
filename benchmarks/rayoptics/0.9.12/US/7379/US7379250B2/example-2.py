"""Zoom lens, 10 elements, 5.944 to 16.941 mm, f/2.793 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d15, d18, d22
    1: (12.795, 1.323, 1.616, 1.011887),
    2: (6.723, 1.807, 7.204, 0.947754),
    3: (1.0, 6.706, 8.028, 0.883047),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 0.0, 0.0, 0.0, -7.83481e-08, 1.59274e-09),
    14: (0.0, -0.000720084, 1.75554e-05, -2.2357e-06, 1.04389e-07, 0.0),
    15: (0.0, 0.000508982, 2.74951e-05, -5.03057e-09, 5.08518e-08, 0.0),
    19: (0.0, -0.000174601, 1.17498e-06, -4.94404e-08, 0.0, 0.0),
    20: (0.0, 0.00012698, -5.04572e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (376.911, 0.7, 1.7725),  # 1
        (5.332, 2.287, None),
        (0.0, 6.542, 1.84666),
        (0.0, 0.1, None),
        (21.767, 0.6, 1.48749),  # 5
        (12.173, 1.016, 1.84666),
        (30.068, d7, None),
        (0.0, 0.1, None),
        (9.074, 1.861, 1.58144),
        (-35.865, 0.1, None),  # 10
        (7.153, 3.004, 1.497),
        (-18.373, 0.7, 1.84666),
        (9.611, 1.806, None),
        (19.498, 2.027, 1.53048),
        (-107.612, d15, None),  # 15
        (-99.708, 1.29, 1.883),
        (5.555, 2.423, 1.69895),
        (61.897, d18, None),
        (29.943, 2.422, 1.53048),
        (-12.994, 2.656, None),  # 20
        (0.0, 1.1, 1.5168),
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
