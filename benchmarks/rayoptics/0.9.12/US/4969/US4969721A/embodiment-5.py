"""Zoom lens, 9 elements, 9.27 to 26.19 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d11, d23
    1: (0.6, 0.8, 13.816, 0.237511),
    2: (7.63, 1.582, 6.004, 0.237576),
    3: (13.116, 0.8, 1.3, 0.23757),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, -0.00026854, 1.3179e-06, -2.8548e-08),
}  # fmt: skip


def rows(d4, d8, d11, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (20.3585, 1.5, 1.84666),  # 1
        (15.4113, 0.32, None),
        (16.3678, 5.2, 1.6968),
        (289.7401, d4, None),
        (53.8105, 0.9, 1.834),  # 5
        (8.8546, 2.3, None),
        (-18.1138, 0.9, 1.6968),
        (36.9531, d8, None),
        (22.7181, 2.2, 1.84666),
        (-24.0, 1.0, 1.6968),  # 10
        (44346.888, d11, None),
        (0.0, 1.5, None),
        (10.7102, 6.2055, 1.70154),
        (-23.6782, 0.2, None),
        (-14.1954, 1.0, 1.84666),  # 15
        (13.929, 2.8026, None),
        (17.408, 5.0, 1.6968),
        (-11.4365, 4.0, None),
        (0.0, 10.1, 1.51633),
        (0.0, 5.1, 1.54771),  # 20
        (0.0, 1.21, None),
        (0.0, 0.6, 1.48749),
        (0.0, d23, None),  # 23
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
