"""Zoom lens, 11 elements, 1 to 9.75 mm, f/1.85 to 2.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d17, d22
    1: (0.14, 2.65, 1.34, 0.2589692),
    2: (2.06, 0.73, 0.52, 1.088707),
    3: (2.6, 0.19, 1.36, 0.2785681),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-3.068, 0.06133, -0.01048, -0.004205, 0.002343),
    17: (-59.48, 0.07172, -0.05099, 0.005965, 0.0),
    18: (-4.437, 0.03052, -0.006496, 0.009474, -0.001915),
}  # fmt: skip


def rows(d5, d10, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (12.404, 0.18, 1.84666),  # 1
        (4.052, 1.21, 1.71299),
        (-17.341, 0.04, None),
        (3.15, 0.6, 1.77249),
        (6.789, d5, None),  # 5
        (4.605, 0.14, 1.88299),
        (1.042, 0.54, None),
        (-1.239, 0.12, 1.71299),
        (1.474, 0.44, 1.84666),
        (-10.154, d10, None),  # 10
        (0.0, 0.33, None),
        (1.589, 0.86, 1.6691),
        (-20.729, 0.04, None),
        (2.119, 0.14, 1.84666),
        (1.189, 0.21, None),  # 15
        (2.082, 0.4, 1.58312),
        (4.282, d17, None),
        (2.376, 0.64, 1.58312),
        (-1.744, 0.12, 1.84666),
        (-3.655, 0.71, None),  # 20
        (0.0, 0.88, 1.51633),
        (0.0, d22, None),  # 22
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
