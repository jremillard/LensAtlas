"""Zoom lens for a compact camera, 9 elements, 82 to 158 mm, f/4.4 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (5.21, 12.899, 28.0688),
    2: (13.997, 5.428, 48.5303),
    3: (18.31, 1.0, 69.3129),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    6: (0.0, -5.1682e-05, 2.1032e-07, -9.5868e-09, 1.468e-10, -8.6682e-13, -9.5748e-16, 1.3103e-17),
    16: (0.0, -3.2114e-05, 1.9507e-07, 4.1842e-09, -7.5382e-11, 7.9392e-13, -5.851e-16, 2.0482e-18),
    19: (0.0, -4.9756e-05, 6.425e-07, -1.6276e-08, 2.6982e-10, -1.5553e-12, 1.7043e-16, -3.1331e-18),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (27.016, 6.0, 1.6935),  # 1
        (-162.243, 1.0, None),
        (-161.398, 1.5, 1.80518),
        (64.048, d4, None),
        (0.0, 1.5, None),  # 5
        (-111.894, 0.956, 1.51728),
        (27.712, 0.481, None),
        (26.428, 0.999, 1.67339),
        (36.197, 4.6, None),
        (112.883, 0.664, 1.75),  # 10
        (43.862, 4.5, 1.51728),
        (-18.004, 0.0, None),
        (0.0, d13, None),
        (-103.181, 1.0, 1.7545),
        (44.391, 1.699, None),  # 15
        (272.257, 2.1, 1.67339),
        (-19.223, 0.52, None),
        (-15.051, 0.9, 1.78831),
        (-99.766, d19, None),  # 19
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
