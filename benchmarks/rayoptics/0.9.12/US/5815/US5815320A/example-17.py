"""Zoom lens, 9 elements, 39.9 to 111.53 mm, f/4 to 8.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d12, d18
    1: (3.55, 3.54, 15.95, 6.069641),
    2: (14.13, 2.7, 7.04, 26.764265),
    3: (26.27, 0.91, 1.08, 54.747053),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.801946, 4.98881e-07, 7.41598e-08, -2.3447e-09, 2.25125e-11),
}  # fmt: skip


def rows(d4, d9, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (31.2, 1.4, 1.84666),  # 1
        (25.79, 0.7, None),
        (23.305, 2.4, 1.48749),
        (85.886, d4, None),
        (0.0, 1.8, None),  # 5
        (-12.893, 2.24, 1.51742),
        (-35.766, 1.51, None),
        (-44.576, 1.8, 1.72825),
        (-18.235, d9, None),
        (32.919, 1.1, 1.84666),  # 10
        (15.271, 4.0, 1.58313),
        (-39.957, d12, None),
        (-28.321, 2.5, 1.84666),
        (-19.575, 0.15, None),
        (-30.748, 1.4, 1.713),  # 15
        (-99.46, 4.09, None),
        (-20.25, 1.7, 1.7432),
        (-145.856, d18, None),  # 18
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
