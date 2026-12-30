"""Zoom lens, 7 elements, 5.1 to 14.73 mm, f/2.88 to 5.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d12, d14, d18
    1: (13.8, 3.35, 1.8, 0.8043334),
    2: (5.83, 7.19, 1.73, 0.8005488),
    3: (1.0, 13.64, 1.7, 0.8025844),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (1.8405, 0.00017291, -3.1233e-05, 2.7181e-06, -2.0058e-08, -1.5634e-09),
    5: (-4.3682, -0.00034001, -1.8294e-05, 1.8281e-06, -3.4433e-08, -1.2103e-09),
    9: (-4.1442, 0.0062368, -0.00043678, 3.4747e-05, -1.5268e-06, 0.0),
    12: (-1.7502, 0.0091889, 3.6227e-05, -8.4335e-06, 2.1996e-06, 0.0),
    14: (2.0238, 0.00020346, -1.7839e-05, 1.1868e-06, -4.4798e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (36.264, 0.8, 1.83481),  # 1
        (5.784, 2.2, None),
        (33.971, 1.0, 1.497),
        (14.45, 1.8, 1.607),
        (-41.485, d5, None),  # 5
        (0.0, 0.35, None),
        (10.975, 1.5, 1.58913),
        (-21.312, 0.2, None),
        (4.227, 2.1, 1.525),
        (-20.068, 0.2, None),  # 10
        (-38.713, 0.9, 1.607),
        (2.889, d12, None),
        (15.309, 1.65, 1.525),
        (-15.08, d14, None),
        (0.0, 1.15, 1.5488),  # 15
        (0.0, 0.4, None),
        (0.0, 0.5, 1.51633),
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
