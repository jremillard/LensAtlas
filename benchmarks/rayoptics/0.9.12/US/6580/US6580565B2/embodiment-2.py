"""Zoom lens, 10 elements, 8.1 to 28.76 mm, f/2.4 to 4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.4  # no value depends on it

POSITIONS = {  # d2, d8, d16, d21
    1: (1.5, 19.2, 3.22, 2.005883),
    2: (8.29, 6.58, 10.78, 2.008808),
    3: (10.41, 1.55, 18.55, 2.010404),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, -0.00054514, -1.0121e-05, -1.031e-07),
}  # fmt: skip


def rows(d2, d8, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (35.643, 3.44, 1.48749),  # 1
        (-65.415, d2, None),
        (-98.93, 1.0, 1.83481),
        (10.61, 2.33, None),
        (-24.066, 1.0, 1.83481),  # 5
        (35.348, 2.38, None),
        (32.636, 2.18, 1.80518),
        (-34.13, d8, None),
        (0.0, 0.9, None),
        (11.98, 2.25, 1.62041),  # 10
        (-361.657, 0.25, None),
        (10.143, 2.7, 1.58913),
        (-51.515, 3.4, 1.80518),
        (9.91, 1.88, None),
        (13.132, 3.09, 1.58913),  # 15
        (10.771, d16, None),
        (17.474, 1.0, 1.48749),
        (9.53, 3.27, 1.60311),
        (-306.48, 1.5, None),
        (0.0, 2.0, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
