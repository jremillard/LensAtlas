"""Zoom lens, 7 elements, 39.33 to 111.1 mm, f/4.86 to 11.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13
    1: (14.51, 9.602802),
    2: (6.58, 37.54606),
    3: (2.84, 74.71841),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (22.142, 0.000115887, 3.41453e-07, 2.99342e-08, -7.24684e-10, 9.31084e-12),
    8: (5.751, 6.66471e-05, 1.67567e-07, 8.31432e-09, -1.42366e-10, 1.07706e-12),
}  # fmt: skip


def rows(d7, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.35, 1.8061),  # 1
        (50.0, 0.15, 1.5254),
        (75.448, 5.96, None),
        (77.034, 1.6, 1.6727),
        (25.481, 4.26, 1.56384),  # 5
        (-14.234, 1.0, None),
        (0.0, d7, None),
        (-81.768, 2.1, 1.52542),
        (-219.349, 0.29, None),
        (-1886.759, 3.65, 1.58144),  # 10
        (-39.872, 3.82, None),
        (-10.918, 1.55, 1.72916),
        (-48.249, d13, None),  # 13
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
