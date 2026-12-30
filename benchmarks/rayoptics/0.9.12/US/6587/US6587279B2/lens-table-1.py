"""Zoom projection lens, 9 elements, 28 to 33.6 mm, f/2 to 2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d7, d14, d18
    1: (10.92, 7.78, 7.27, 0.6, 7.541033),
    2: (8.74, 5.02, 10.53, 2.28, 7.540025),
    3: (6.98, 1.81, 13.77, 4.0, 7.468365),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.458e-05, -5.5807e-08, 6.15709e-11, -1.19603e-12),
}  # fmt: skip


def rows(d2, d4, d7, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (145.54, 1.4, 1.48749),  # 1
        (16.18, d2, None),
        (22.67, 4.1, 1.64769),
        (240.05, d4, None),
        (38.88, 3.42, 1.67003),  # 5
        (-54.53, 1.2, 1.84666),
        (1271.34, d7, None),
        (28.25, 1.5, 1.53172),
        (19.2, 4.0, None),
        (-12.0, 1.74, 1.84666),  # 10
        (88.16, 6.9, 1.497),
        (-17.85, 0.2, None),
        (-143.17, 4.47, 1.834),
        (-29.84, d14, None),
        (76.62, 5.04, 1.835),  # 15
        (-70.92, 5.29, None),
        (0.0, 29.2, 1.5168),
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
