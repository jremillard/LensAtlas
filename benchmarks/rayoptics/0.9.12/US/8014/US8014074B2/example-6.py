"""Viewfinder, 4 elements, 51.11 to 48.73 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9
    1: (2.56, 2.14),
    2: (0.7, 4.0),
    3: (4.19, 0.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (6.36602, 8.23819e-07, -1.7775e-07, 6.76616e-10, -1.56161e-12),
    8: (-1.26111, 1.03583e-05, -1.41272e-07, 6.62637e-11, 1.78319e-13),
    10: (0.156975, -2.45955e-05, -4.59917e-08, 2.9186e-10, -2.25989e-12),
    12: (11.6956, 8.1584e-06, -1.21407e-08, 1.10325e-09, -2.98027e-12),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.6, None),  # 1
        (0.0, 1.0, 1.58306),
        (0.0, 3.3, None),
        (0.0, 83.8, 1.65844),
        (0.0, 0.69, None),  # 5
        (-278.467, 1.75, 1.58306),
        (48.037, d7, None),
        (28.487, 4.72, 1.5247),
        (-115.198, d9, None),
        (18.138, 5.25, 1.5247),  # 10
        (-43.017, 2.92, None),
        (-58.747, 2.97, 1.49171),
        (13.398, 22.0, None),
        (0.0, 0.0, None),  # 14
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
