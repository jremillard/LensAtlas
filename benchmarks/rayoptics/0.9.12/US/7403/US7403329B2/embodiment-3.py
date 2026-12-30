"""Zoom lens, 7 elements, 4.536 to 12.887 mm, f/2.6768 to 4.5083. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d11, d13, d18
    1: (13.46349, 1.72541, 1.2, 1.20758),
    2: (5.72601, 0.6, 6.55121, 1.18734),
    3: (1.5, 1.78838, 7.63629, 1.20631),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00041214, 5.9789e-06, -1.4243e-06),
    6: (0.0, -0.0011522, -5.464e-05, -1.6607e-06),
    16: (0.0, 0.00073474, 1.3929e-05, -2.0651e-06),
}  # fmt: skip


def rows(d4, d11, d13, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (59.5785, 0.8, 1.7432),  # 1
        (5.202, 1.7628, None),
        (7.409, 1.8, 1.80518),
        (12.1145, d4, None),
        (0.0, -0.2, None),  # 5
        (3.8043, 2.0, 1.8061),
        (14.5, 0.6, 1.84666),
        (3.354, 0.35, None),
        (12.641, 1.3, 1.7725),
        (-8.3014, 0.8126, None),  # 10
        (0.0, d11, None),
        (-31.5077, 0.6, 1.801),
        (24.0651, d13, None),
        (0.0, 0.6, 1.7432),
        (0.0, 1.6, 1.7432),  # 15
        (-8.8748, 0.7, None),
        (0.0, 0.7, 1.51633),
        (0.0, d18, None),  # 18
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
