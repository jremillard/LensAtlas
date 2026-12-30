"""Zoom lens, 5 elements, 3.27459 to 8.46658 mm, f/2.8347 to 4.8166. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.16  # no value depends on it

POSITIONS = {  # d2, d7, d12, d13
    1: (4.59902, 0.5783, 0.58496, 0.000146),
    2: (2.33423, 2.0221, 0.57612, -0.002987),
    3: (0.65744, 4.71846, 0.58491, 0.00376),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.016114, 0.0024254, -0.00012403),
    2: (0.0, -0.02212, 0.0049977, -0.00031633),
    4: (-3.6667, 0.01488, -0.0019691, 0.0),
    5: (0.0, 0.011657, -0.0027078, 0.0010504),
    7: (3.2972, -0.011181, 0.0024364, -0.00089622),
    9: (0.0, -0.006, 0.0, 0.0),
    10: (-1.8635, 0.0016675, 0.00021495, -3.934e-05),
}  # fmt: skip


def rows(d2, d7, d12, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-45.008, 0.899, 1.52542),  # 1
        (3.9568, d2, None),
        (0.0, 0.6693, None),
        (2.6162, 1.3155, 1.52542),
        (-3.3324, 0.9734, None),  # 5
        (-8.5682, 1.1515, 1.60687),
        (3.4544, d7, None),
        (14.9964, 0.1, 1.60687),
        (7.0, 1.2081, 1.52542),
        (-4.9165, 0.8, None),  # 10
        (0.0, 0.5, 1.51633),
        (0.0, d12, None),
        (0.0, d13, None),  # 13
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
