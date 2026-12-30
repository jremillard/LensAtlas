"""Zoom lens, 5 elements, 39.33 to 67.55 mm, f/4.65 to 7.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9
    1: (12.603, 10.194353),
    2: (7.334, 22.590338),
    3: (3.311, 38.845953),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (44.760992, 5.9233e-05, -5.97725e-07, 3.25751e-08, -4.90799e-10),
    6: (-13967.5713069, 2.6458e-06, 1.38296e-06, -1.81813e-08, 1.09335e-10),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (30.8562, 2.0, 1.52542),  # 1
        (49.5774, 1.5, None),
        (-128.1934, 1.45, 1.60562),
        (11.219, 11.48, 1.51633),
        (-13.125, d5, None),  # 5
        (-326.3644, 2.0, 1.52542),
        (-67.7636, 6.76, None),
        (-11.2906, 1.5, 1.51633),
        (-122.4235, d9, None),  # 9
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
