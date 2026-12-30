"""Zoom lens, 8 elements, 4.37 to 25.1 mm, f/2.6 to 6.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (17.75, 1.51, 2.3, 4.71),
    2: (4.06, 4.85, 5.43, 6.01),
    3: (0.5, 10.81, 11.49, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.91736e-05, -9.82214e-06, 1.38631e-07, -5.91818e-10),
    2: (-0.761, 0.000348404, -1.19235e-05, -1.21454e-07, 0.0),
    3: (0.0, 0.000288704, 0.0, 0.0, 0.0),
    4: (0.0, 6.16666e-05, 2.32444e-06, -6.29438e-07, 1.38917e-08),
    6: (-0.373, 0.000206263, -8.01337e-06, 9.59479e-07, 0.0),
    9: (-0.859, -0.000745192, 5.5646e-05, 0.0, 0.0),
    10: (0.0, -0.000362399, 2.08596e-05, 4.79844e-06, 0.0),
    12: (0.0, 0.000840737, -2.54416e-05, 0.0, 0.0),
    14: (0.0, 0.00018996, -3.4151e-06, 4.60717e-08, 0.0),
    15: (0.0, -5.5669e-05, -1.341e-05, -3.2484e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (290.65, 0.45, 1.7432),  # 1
        (4.462, 1.3, None),
        (8.425, 2.0, 1.63493),
        (31.783, d4, None),
        (0.0, 0.1, None),  # 5
        (4.583, 1.99, 1.7432),
        (31.019, 0.35, 1.68893),
        (3.996, 0.51, None),
        (5.972, 1.27, 1.497),
        (-13.931, d10, None),  # 10
        (-164.384, 0.5, 1.53071),
        (9.954, d12, None),
        (68.341, 1.8, 1.53071),
        (-10.335, d14, None),
        (-25.0, 0.6, 1.51633),  # 15
        (-25.0, 0.35, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 18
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
