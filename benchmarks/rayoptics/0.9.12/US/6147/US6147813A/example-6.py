"""Zoom lens, 3 elements, 28 to 52.64 mm, f/6.73 to 12.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6
    1: (21.2939, 5.149994),
    2: (14.9301, 18.32179),
    3: (10.8678, 34.12907),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-15.16338, -0.00102141, 9.15998e-06, -9.12082e-07, 3.75789e-08),
    3: (119.9333, 0.000333329, -2.00134e-05, 1.10457e-06, -1.10016e-07),
    5: (0.056179, -2.09348e-05, -4.74971e-07, 1.08695e-08, -3.66632e-11),
}  # fmt: skip


def rows(d4, d6):
    """Surfaces 1 to 6: radius (0 is flat), thickness, index."""
    return [
        (-20.6222, 1.94774, 1.749145),  # 1
        (61.8776, 0.449494, None),
        (47.4541, 3.0, 1.55994),
        (-7.9449, d4, None),
        (-12.7133, 1.0, 1.487),  # 5
        (-361.145, d6, None),  # 6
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
