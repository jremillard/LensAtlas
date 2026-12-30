"""Zoom lens, 6 elements, 32.5 to 65 mm, f/4.6 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (9.22, 9.831635),
    2: (6.04, 19.132541),
    3: (2.25, 41.303658),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.000141983, 1.49595e-06, 2.36383e-08, 0.0),
    10: (0.0, 6.99867e-05, 3.82348e-07, 5.29087e-09, 3.39176e-11),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (14.571, 2.3, 1.48749),  # 1
        (56.79, 0.79, None),
        (-22.064, 1.37, 1.834),
        (40.56, 0.64, None),
        (-60.126, 1.75, 1.688931),  # 5
        (-31.198, 1.51, None),
        (26.838, 3.8, 1.48749),
        (-10.92, 0.6, None),
        (0.0, d9, None),
        (-31.825, 2.67, 1.73077),  # 10
        (-20.154, 3.71, None),
        (-8.978, 1.4, 1.712995),
        (-47.202, d13, None),  # 13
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
