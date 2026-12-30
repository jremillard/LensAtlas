"""Zoom lens, 4 elements, 3.6 to 10.8 mm, f/2.8 to 4.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

POSITIONS = {  # d2, d5, d7, d11
    1: (4.83, 0.31, 0.7, 0.535301),
    2: (2.36, 0.4, 3.09, 0.424073),
    3: (0.2, 0.85, 4.8, 0.373287),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00432714, 0.000414536, -3.27778e-05),
    2: (0.0, 0.00138944, 0.00102204, 5.50333e-05),
    4: (-0.977, 0.0012528, -0.00201568, 0.0),
    5: (0.0, 0.0291744, -0.0110534, 0.0019886),
    7: (-0.752, -0.00187308, 0.0247042, -0.00543689),
    9: (-4.7, -0.00743924, -9.40285e-05, 1.07428e-05),
}  # fmt: skip


def rows(d2, d5, d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-6.301, 0.5, 1.52542),  # 1
        (6.669, d2, None),
        (0.0, 0.0, None),
        (2.086, 1.32, 1.52542),
        (-3.231, d5, None),  # 5
        (18.094, 0.5, 1.60687),
        (1.822, d7, None),
        (-12.307, 1.07, 1.52542),
        (-3.906, 2.64, None),
        (0.0, 0.5, 1.51633),  # 10
        (0.0, d11, None),  # 11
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
