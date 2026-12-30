"""Zoom lens, 5 elements, 4.5 to 12.8 mm, f/3.2 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (8.7, 2.407, 3.148),
    2: (3.241, 6.207, 3.021),
    3: (1.2, 10.06, 2.958),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00159, -2.27e-05, -6.39e-07, 2.58e-08),
    3: (0.0, -0.000805, -0.000284, 8.24e-08, 2.48e-07),
    4: (0.0, 7.26e-05, -0.000427, 2.03e-05, -4.13e-07),
    6: (0.0, -0.00378, -0.000665, -8.12e-05, -3.08e-05),
    7: (0.0, 0.0104, -0.00347, 0.000374, -2.49e-05),
    8: (0.0, 0.000162, -0.000924, 0.000122, 7.93e-05),
    9: (0.0, -0.00697, 0.00303, -0.000557, 0.00023),
    10: (0.0, 0.00255, 7.64e-05, -8.03e-06, 6.51e-07),
    11: (0.0, 0.00277, 0.000186, -2.56e-05, 1.94e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-23.793, 0.8, 1.7725),  # 1
        (4.496, 0.931, None),
        (6.117, 1.425, 1.80518),
        (17.663, d4, None),
        (0.0, 0.2, None),  # 5
        (3.383, 1.804, 1.61154),
        (-4.476, 0.352, None),
        (25.245, 0.8, 1.80518),
        (2.703, d9, None),
        (125.496, 1.101, 2.0017),  # 10
        (-24.236, d11, None),
        (0.0, 0.3, 1.5168),
        (0.0, 0.54, None),  # 13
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
