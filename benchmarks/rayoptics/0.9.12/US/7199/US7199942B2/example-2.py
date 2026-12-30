"""Zoom lens, 11 elements, 6.28 to 61.57 mm, f/1.85 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d11, d17, d20, d22
    1: (0.7, 19.34, 6.72, 4.34, 0.996513),
    2: (12.54, 7.5, 3.17, 7.89, 0.998285),
    3: (19.2, 0.84, 9.48, 1.58, 1.013462),
}

ASPHERES = {  # surface: K, A4, A6
    12: (-0.500073, -6.09516e-05, -2.37695e-07),
    17: (5436.3, 0.000233393, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (39.498, 1.2, 2.0033),  # 1
        (22.737, 4.78, 1.5924),
        (-687.265, 0.2, None),
        (20.473, 3.33, 1.5924),
        (87.94, d5, None),  # 5
        (66.529, 0.7, 1.696797),
        (5.916, 2.95, None),
        (-14.937, 0.6, 1.48749),
        (14.803, 0.57, None),
        (10.951, 1.15, 1.92286),  # 10
        (20.569, d11, None),
        (9.943, 3.05, 1.6935),
        (-41.794, 2.0, None),
        (0.0, 1.6, None),
        (80.742, 0.6, 1.805181),  # 15
        (6.725, 2.53, 1.48749),
        (293.66, d17, None),
        (12.639, 2.3, 1.804),
        (-23.953, 0.6, 1.834),
        (603.052, d20, None),  # 20
        (0.0, 2.21, 1.51633),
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
