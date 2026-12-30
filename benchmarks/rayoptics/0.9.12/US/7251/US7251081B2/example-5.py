"""Zoom lens, 12 elements, 6.75 to 77.6 mm, f/2.6 to 5.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.34  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d26
    1: (2.0738, 23.72235, 8.3891, 2.95227, 1.479688),
    2: (16.32382, 8.13082, 3.70034, 17.69181, 1.48005),
    3: (25.17225, 1.27118, 2.18059, 29.46637, 1.480666),
}

ASPHERES = {  # surface: K, A6, A8
    17: (-1.2398, -1.2277e-07, -9.868e-10),
}  # fmt: skip


def rows(d5, d10, d15, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (58.0075, 1.2, 1.805182),  # 1
        (34.1633, 3.5, 1.603001),
        (-428.1467, 0.1, None),
        (33.854, 2.5, 1.49782),
        (142.0901, d5, None),  # 5
        (495.832, 1.0, 1.882997),
        (10.0959, 2.8, None),
        (-14.837, 1.0, 1.58913),
        (12.2952, 2.3, 1.808095),
        (-249.3612, d10, None),  # 10
        (0.0, 0.5, None),
        (13.7682, 2.3, 1.49782),
        (-30.3672, 1.3184, None),
        (-12.2059, 1.0, 1.84666),
        (-20.6505, d15, None),  # 15
        (124.0192, 2.2, 1.80432),
        (-16.4504, 0.1, None),
        (8.1826, 3.6, 1.49782),
        (-18.9275, 1.1, 1.882997),
        (8.8897, d20, None),  # 20
        (16.0881, 1.7, 1.49782),
        (126.975, 5.55855, None),
        (0.0, 1.6, 1.54437),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),  # 25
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
