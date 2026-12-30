"""Zoom lens, 9 elements, 1 to 1.46 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d18
    1: (0.6412, 1.496737),
    2: (0.3652, 1.671892),
    3: (0.1209, 1.898007),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.0252119, 0.104986, 0.20058, -0.338823),
}  # fmt: skip


def rows(d8, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (2.9614, 0.1422, 1.58913),  # 1
        (9.1414, 0.0041, None),
        (1.8778, 0.0488, 1.8061),
        (0.6423, 0.3088, None),
        (7.179, 0.0528, 1.6779),  # 5
        (1.2023, 0.1881, None),
        (1.1365, 0.1219, 1.80518),
        (2.2346, d8, None),
        (1.7117, 0.2832, 1.8061),
        (-5.6534, 0.0926, None),  # 10
        (0.8377, 0.1016, 1.8061),
        (2.6212, 0.0913, None),
        (-2.1878, 0.1593, 1.84666),
        (0.8525, 0.0731, None),
        (-8.3985, 0.0914, 1.51633),  # 15
        (-0.9428, 0.0041, None),
        (-34.2275, 0.0943, 1.51633),
        (-1.1567, d18, None),  # 18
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
