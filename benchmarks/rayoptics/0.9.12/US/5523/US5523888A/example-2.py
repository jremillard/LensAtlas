"""Zoom lens, 14 elements, 28.84 to 101.28 mm, f/3.8 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d19, d25
    1: (6.0, 2.6, 10.65, 5.222393),
    2: (3.54, 11.98, 4.39, 21.85366),
    3: (0.5, 26.3, 0.69, 41.50357),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.1335, -1.75e-08, -3.129e-09, -2.4e-11),
    19: (-0.3231, 1.318e-05, -3.665e-08, -7.598e-10),
}  # fmt: skip


def rows(d5, d10, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (-71.13, 1.3, 1.804),  # 1
        (23.11, 3.5, 1.80518),
        (314.23, 0.45, None),
        (282.2, 1.1, 1.59551),
        (38.53, d5, None),  # 5
        (38.86, 1.0, 1.84666),
        (19.11, 3.0, 1.48749),
        (3090.15, 0.3, None),
        (28.26, 3.3, 1.618),
        (-48.98, d10, None),  # 10
        (-18.17, 0.87, 1.64769),
        (-67.16, 1.1, None),
        (0.0, 1.1, None),
        (-146.59, 0.8, 1.48749),
        (33.69, 2.68, 1.84666),  # 15
        (-46.03, 4.65, None),
        (35.62, 1.1, 1.84666),
        (12.07, 5.6, 1.58313),
        (-25.78, d19, None),
        (-56.4, 4.3, 1.84666),  # 20
        (-18.35, 0.2, None),
        (-22.09, 1.3, 1.8061),
        (437.79, 4.94, None),
        (-17.68, 1.5, 1.7859),
        (-143.98, d25, None),  # 25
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
