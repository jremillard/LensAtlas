"""Zoom lens, 12 elements, 3.75 to 36.48 mm, f/1.85 to 2.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.19  # no value depends on it

POSITIONS = {  # d5, d10, d16, d19, d21
    1: (0.6, 10.3, 4.22, 3.42, 1.788349),
    2: (5.45, 5.45, 1.89, 5.75, 1.785072),
    3: (10.3, 0.59, 4.54, 3.1, 1.808857),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.12914, 1.3372e-05, -1.6859e-05, -1.8417e-06, -2.1736e-07),
    11: (-0.92616, -5.5199e-05, 3.4183e-06, -3.7245e-07, 1.3773e-08),
    17: (-5.9992, 5.8365e-05, 4.8033e-06, -1.3664e-06, 7.7664e-08),
}  # fmt: skip


def rows(d5, d10, d16, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (53.219, 1.0, 1.84666),  # 1
        (13.909, 5.05, 1.60311),
        (-58.975, 0.17, None),
        (13.442, 2.49, 1.883),
        (49.007, d5, None),  # 5
        (46.478, 0.5, 1.883),
        (3.872, 2.0, None),
        (-6.02, 0.5, 1.6691),
        (5.068, 2.03, 1.84666),
        (-58.52, d10, None),  # 10
        (8.643, 1.8, 1.8061),
        (-565.779, 0.9, None),
        (0.0, 0.9, None),
        (17.755, 0.5, 1.84666),
        (5.706, 2.01, 1.48749),  # 15
        (99.482, d16, None),
        (11.821, 2.59, 1.58313),
        (-6.181, 0.5, 1.84666),
        (-10.379, d19, None),
        (0.0, 3.6, 1.51633),  # 20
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
