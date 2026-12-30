"""Zoom lens, 9 elements, 5.97 to 16.87 mm, f/2.6 to 4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d15, d17, d19
    1: (19.78, 5.46, 3.893, 1.000384),
    2: (8.29, 10.89, 3.715, 0.9997124),
    3: (1.5, 19.928, 3.321, 0.9999627),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000418878, -5.57084e-06, 2.338e-08, -4.13692e-09, 8.10103e-11, -3.2028e-12, 8.61126e-14, -1.22318e-15),
    8: (0.0, -7.69893e-05, 1.9748e-07, -6.39629e-08, 1.5088e-09, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -7.59877e-05, -1.20101e-05, 6.80472e-07, -5.79809e-08, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, -5.31574e-05, 5.73963e-06, -3.63619e-07, 1.26225e-08, -1.64982e-10, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (63.096, 1.2, 1.7433),  # 1
        (9.022, 1.62, None),
        (16.486, 1.2, 1.8061),
        (6.973, 2.71, None),
        (14.807, 2.46, 1.7552),  # 5
        (0.0, d6, None),
        (0.0, 1.0, None),
        (10.963, 1.59, 1.8155),
        (39.731, 1.19, None),
        (7.5, 1.0, 1.834),  # 10
        (5.0, 2.32, 1.48749),
        (16.948, 0.86, 1.84666),
        (6.625, 0.54, None),
        (21.195, 1.98, 1.48749),
        (-13.271, d15, None),  # 15
        (12.921, 1.83, 1.5168),
        (37.822, d17, None),
        (0.0, 1.98, 1.5168),
        (0.0, d19, None),  # 19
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
