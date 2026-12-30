"""Zoom lens, 10 elements, 29 to 67.8 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d18, d21
    1: (32.495, 0.308, 2.3, 37.7475),
    2: (9.2, 7.583, 12.205, 37.69172),
    3: (0.754, 13.75, 20.6, 37.62174),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8
    2: (0.0, 0.0271, 1.69e-05, 1.48e-08, 5.17e-11),
}  # fmt: skip


def rows(d6, d17, d18, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (67.22, 1.9, 1.72),  # 1
        (0.0, 7.75, None),
        (-281.22, 1.5, 1.834),
        (71.55, 2.0, None),
        (35.45, 3.9, 1.76182),  # 5
        (214.68, d6, None),
        (39.01, 3.1, 1.60311),
        (-903.41, 1.8, None),
        (0.0, 0.7, None),
        (24.76, 4.5, 1.48749),  # 10
        (96.37, 0.28, None),
        (19.74, 4.2, 1.48749),
        (44.96, 1.15, None),
        (-580.44, 3.0, 1.84666),
        (17.07, 2.05, None),  # 15
        (135.51, 2.6, 1.78472),
        (-39.57, d17, None),
        (0.0, d18, None),
        (-43.44, 1.3, 1.834),
        (-51.8, 2.3, 1.48749),  # 20
        (-36.81, d21, None),  # 21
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
                coefs=[*terms],  # starts with r^2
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
