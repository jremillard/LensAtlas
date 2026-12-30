"""Zoom lens, 7 elements, 5.9 to 17.06 mm, f/2.79 to 4.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (16.375, 5.535, 2.584, 1.707891),
    2: (5.429, 11.342, 3.269, 1.707295),
    3: (2.471, 17.988, 2.632, 1.702983),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.524595, -4.27005e-05, 4.98214e-06, -1.27066e-07, -3.65007e-10),
    6: (-3.918027, -0.00022715, -2.05677e-05, -6.76607e-08, -3.48492e-08),
    11: (-683.25972, 0.000511578, -5.51033e-05, 2.85737e-06, -6.07086e-08),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (86.836, 1.3, 1.751),  # 1
        (5.192, 1.9, None),
        (8.969, 1.9, 1.847),
        (19.527, d4, None),
        (0.0, 0.65, None),  # 5
        (8.908, 2.72, 1.515),
        (-13.185, 0.13, None),
        (12.139, 1.97, 1.804),
        (-5.374, 0.6, 1.648),
        (4.841, d10, None),  # 10
        (46.665, 1.63, 1.515),
        (-18.405, d12, None),
        (0.0, 2.35, 1.517),
        (0.0, d14, None),  # 14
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
