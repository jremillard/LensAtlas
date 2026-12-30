"""Zoom lens, 11 elements, 6.455 to 73 mm, f/2.9 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d11, d20, d22, d26
    1: (1.2377, 22.34738, 4.27526, 4.00252, 2.865026),
    2: (27.99786, 6.37073, 8.94103, 7.21263, 2.864922),
    3: (32.49665, 1.6704, 22.08945, 2.29346, 2.864662),
}

ASPHERES = {  # surface: K, A6, A8
    7: (-0.2191, 5.3762e-07, -1.9516e-08),
    13: (-1.3875, -3.9658e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d20, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (148.3206, 1.3, 1.90366),  # 1
        (43.5184, 4.3, 1.49782),
        (-85.8885, 0.1, None),
        (34.4697, 3.4, 1.748099),
        (137.5473, d5, None),  # 5
        (-419.865, 1.0, 1.883),
        (6.6692, 2.7, None),
        (-13.7456, 1.0, 1.816),
        (741.6137, 0.2, None),
        (21.2415, 2.0, 1.84666),  # 10
        (-27.5161, d11, None),
        (0.0, 0.5, None),
        (12.9073, 2.0, 1.58313),
        (-57.0734, 0.1, None),
        (6.2516, 3.4, 1.456),  # 15
        (-24.9367, 0.6, None),
        (-24.0879, 1.0, 1.90265),
        (6.0664, 1.0, None),
        (36.9859, 2.0, 1.603001),
        (-15.2842, d20, None),  # 20
        (12.543, 1.7, 1.49782),
        (49.9643, d22, None),
        (0.0, 1.65, 1.51633),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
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
