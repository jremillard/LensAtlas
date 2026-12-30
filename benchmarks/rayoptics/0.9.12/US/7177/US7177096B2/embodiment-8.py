"""Zoom lens, 5 elements, 4.60 to 13.80 mm, f/3.5 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (8.37, 5.1, 1.350715),
    2: (4.21, 6.92, 1.358643),
    3: (0.29, 12.08, 1.366479),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00045858, -0.00011575, 4.328e-06),
    4: (0.0, -0.00061915, -0.00012546, 0.0),
    6: (0.0, -0.00020734, -3.1329e-05, 0.0),
    9: (0.0, 0.0087631, 0.0016974, 2.2e-05),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.5, 1.883),  # 1
        (3.952, 1.15, None),
        (9.514, 0.87, 1.84666),
        (219.244, d4, None),
        (0.0, 0.2, None),  # 5
        (3.595, 0.99, 1.834),
        (125.0, 1.24, 1.83392),
        (2.946, 1.6, 1.58636),
        (17.684, d9, None),
        (0.0, 0.9, 1.51633),  # 10
        (0.0, d11, None),  # 11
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
