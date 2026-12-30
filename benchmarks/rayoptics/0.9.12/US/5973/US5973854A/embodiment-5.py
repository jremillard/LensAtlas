"""Zoom lens, 15 elements, 22.5 to 215 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d28, d30
    1: (0.899, 20.515, 4.85, 5.0, 30.201473),
    2: (23.977, 9.987, 1.35, 35.588, 30.20531),
    3: (49.067, 0.7, 0.45, 49.74, 30.206694),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    6: (0.0, 6.9611e-06, -3.7206e-08, 7.695e-10, -9.4276e-12, 7.0697e-14, -2.6153e-16, 3.7459e-19),
    25: (0.0, -7.1695e-06, -1.5748e-08, -8.401e-09, -1.0079e-11, 8.3934e-13, 2.1563e-14, -2.7577e-16),
    26: (0.0, 6.5921e-05, 2.9931e-07, -1.1278e-08, -3.2202e-11, 2.2495e-12, 1.717e-14, -3.6261e-16),
}  # fmt: skip


def rows(d5, d13, d20, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (107.421, 1.8, 1.834),  # 1
        (53.902, 6.4, 1.4931),
        (-386.515, 0.1, None),
        (53.023, 5.34, 1.4931),
        (693.135, d5, None),  # 5
        (85.521, 1.0, 1.6172),
        (15.211, 6.63, None),
        (-35.778, 1.0, 1.7545),
        (45.101, 0.1, None),
        (27.849, 3.51, 1.75),  # 10
        (-36.989, 1.12, None),
        (-21.082, 1.0, 1.7545),
        (374.638, d13, None),
        (0.0, 0.5, None),
        (21.738, 3.2, 1.48749),  # 15
        (-55.138, 0.1, None),
        (21.126, 3.24, 1.48749),
        (-111.76, 1.64, None),
        (-31.278, 1.0, 1.80741),
        (59.812, d20, None),  # 20
        (22.84, 3.66, 1.50378),
        (-31.96, 0.1, None),
        (-55.493, 2.41, 1.7985),
        (-29.617, 0.27, None),
        (-86.437, 1.0, 1.77551),  # 25
        (29.561, 0.1, None),
        (13.303, 1.0, 1.48749),
        (13.105, d28, None),
        (25.597, 1.51, 1.7545),
        (28.95, d30, None),  # 30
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
