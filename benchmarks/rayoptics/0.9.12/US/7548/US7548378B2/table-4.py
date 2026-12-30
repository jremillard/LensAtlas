"""Zoom projection lens, 15 elements, 15.91 to 30.78 mm, f/2.29 to 3.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d11, d15, d26, d30
    1: (1.32, 4.72, 25.56, 34.0, 0.4880088),
    2: (6.58, 3.87, 11.95, 43.19, 0.4743629),
    3: (4.07, 3.48, 0.79, 57.25, 0.4471278),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (3.58348, 4.02837e-05, -1.20089e-07, 1.28696e-09, -7.56961e-12, 2.3957e-14),
    21: (19.1524, 2.44459e-05, 2.08409e-09, 2.10206e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d15, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (116.409, 2.2, 1.48749),  # 1
        (0.0, d2, None),
        (94.316, 2.0, 1.8061),
        (14.076, 5.58, None),
        (-32.666, 1.65, 1.834),  # 5
        (61.626, 4.14, 1.68893),
        (-21.021, 1.12, None),
        (-14.98, 1.81, 1.8042),
        (-48.956, 0.2, None),
        (0.0, 2.6, 1.7847),  # 10
        (-35.688, d11, None),
        (-15.385, 1.55, 1.6727),
        (-21.213, 0.2, None),
        (0.0, 2.32, 1.53172),
        (-51.631, d15, None),  # 15
        (27.864, 5.33, 1.497),
        (-70.093, 0.2, None),
        (58.924, 2.5, 1.48749),
        (663.232, 7.52, None),
        (-27.586, 4.23, 1.8061),  # 20
        (-75.819, 4.48, None),
        (-144.15, 3.15, 1.62004),
        (-28.409, 0.2, None),
        (-4677.105, 1.4, 1.8061),
        (21.484, 7.36, 1.497),  # 25
        (-31.018, d26, None),
        (-100.0, 3.0, 1.76182),
        (-44.0, 0.66, None),
        (0.0, 3.0, 1.48745),
        (0.0, d30, None),  # 30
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
