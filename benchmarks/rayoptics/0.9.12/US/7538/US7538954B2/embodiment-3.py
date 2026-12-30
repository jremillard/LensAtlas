"""Zoom lens, 9 elements, 8 to 23.6 mm, f/2 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.4  # no value depends on it

POSITIONS = {  # d6, d13, d16, d18
    1: (17.31, 4.96, 5.01, -0.005029),
    2: (6.86, 10.51, 4.66, -0.014224),
    3: (1.02, 21.67, 2.0, -0.012731),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-0.31892, -8.6152e-06, -1.7048e-06, 2.4906e-08, 7.0283e-12, 3.6549e-12),
    6: (25.48, -7.8648e-05, -1.4196e-06, 5.5041e-09, 5.8774e-10, -3.1411e-12),
    7: (0.087963, -0.00017294, -2.5771e-06, 2.4522e-09, -2.4805e-09, -8.5975e-11),
    8: (11.349, 0.0001994, -6.8541e-08, -7.6962e-08, -1.1793e-09, -3.8424e-11),
    14: (9.0834, -9.1048e-05, 9.1774e-06, -4.7978e-07, 9.3997e-09, -1.5408e-11),
}  # fmt: skip


def rows(d6, d13, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (21.071, 0.9, 1.883),  # 1
        (9.175, 2.21, None),
        (99.207, 0.8, 1.75148),
        (15.036, 1.64, None),
        (16.442, 2.01, 1.84666),  # 5
        (59.06, d6, None),
        (8.502, 2.53, 1.7725),
        (-104.529, 0.2, None),
        (30.853, 2.43, 1.8494),
        (-8.809, 0.84, 1.66073),  # 10
        (5.468, 1.14, None),
        (-142.212, 1.21, 1.487),
        (-18.745, d13, None),
        (25.747, 2.6, 1.58913),
        (-13.16, 0.7, 1.72511),  # 15
        (-41.848, d16, None),
        (0.0, 1.0, 1.51633),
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
