"""Zoom lens, 7 elements, 5.91 to 17.06 mm, f/2.8 to 4.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (16.61, 4.974, 2.675, 1.706369),
    2: (5.8, 11.509, 2.784, 1.702197),
    3: (2.5, 17.6734, 2.675, 1.696432),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.559111, -1.66786e-05, -3.51578e-07, -3.18581e-08, -7.83358e-10),
    6: (-3.569515, -0.000240665, -3.60723e-05, -1.31973e-06, 3.28949e-08),
    7: (0.617655, -3.91816e-05, -1.18013e-05, -1.7914e-06, 1.10012e-07),
    12: (-23.070513, -0.000767529, 2.83532e-05, -5.00196e-07, -2.80553e-09),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (81.976, 1.3, 1.806),  # 1
        (5.26, 1.53, None),
        (8.493, 2.08, 1.847),
        (22.756, d4, None),
        (0.0, 0.65, None),  # 5
        (8.232, 2.63, 1.515),
        (-12.408, 0.14, None),
        (12.68, 1.91, 1.804),
        (-5.543, 0.6, 1.648),
        (4.56, d10, None),  # 10
        (50.1, 1.77, 1.515),
        (-14.253, d12, None),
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
