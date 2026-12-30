"""Zoom lens, 14 elements, 35 to 110.12 mm, f/3.7 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d10, d19, d25
    1: (6.86, 0.93, 2.26, 15.29, 5.275056),
    2: (3.28, 4.5, 19.08, 6.95, 18.344936),
    3: (0.94, 6.85, 23.81, 1.24, 46.554408),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.377, 1.57e-05, 3.17e-08, -8.36e-10),
}  # fmt: skip


def rows(d5, d8, d10, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (-209.03, 1.3, 1.804),  # 1
        (127.91, 0.41, None),
        (143.81, 3.0, 1.80518),
        (-90.07, 1.1, 1.66998),
        (50.47, d5, None),  # 5
        (36.53, 1.0, 1.84666),
        (25.31, 3.8, 1.48749),
        (-1105.62, d8, None),
        (36.04, 3.2, 1.56873),
        (-160.41, d10, None),  # 10
        (0.0, 1.3, None),
        (-21.36, 0.87, 1.64769),
        (-289.38, 2.0, None),
        (-78.97, 0.78, 1.48749),
        (46.97, 2.1, 1.84666),  # 15
        (-48.67, 5.6, None),
        (32.95, 1.1, 1.84666),
        (14.36, 5.5, 1.58313),
        (-27.03, d19, None),
        (-30.81, 3.5, 1.84666),  # 20
        (-19.27, 0.2, None),
        (-30.53, 1.3, 1.8061),
        (-115.65, 4.89, None),
        (-18.03, 1.5, 1.7859),
        (-118.71, d25, None),  # 25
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
