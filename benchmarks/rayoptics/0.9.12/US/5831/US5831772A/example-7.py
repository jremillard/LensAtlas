"""Zoom lens, 9 elements, 39.22 to 104.48 mm, f/3.8 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d17
    1: (3.0, 11.92, 7.111055),
    2: (8.07, 5.49, 25.56384),
    3: (16.62, 1.14, 47.873387),
}

ASPHERES = {  # surface: K, A4, A6
    9: (0.0, -7.724e-06, 1.957e-08),
}  # fmt: skip


def rows(d4, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (35.91, 1.5, 1.84666),  # 1
        (25.67, 0.5, None),
        (21.51, 2.5, 1.48749),
        (385.5, d4, None),
        (0.0, 2.0, None),  # 5
        (-15.09, 1.2, 1.51633),
        (262.7, 6.4, 1.6398),
        (-21.33, 5.0, None),
        (73.52, 5.1, 1.58313),
        (-11.56, 1.1, 1.84666),  # 10
        (-19.76, d11, None),
        (-33.37, 2.3, 1.84666),
        (-20.92, 0.12, None),
        (-37.64, 1.4, 1.713),
        (283.02, 5.0, None),  # 15
        (-16.74, 1.7, 1.713),
        (-112.18, d17, None),  # 17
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
