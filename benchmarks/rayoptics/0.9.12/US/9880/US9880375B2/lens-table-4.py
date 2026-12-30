"""Zoom lens, 9 elements, 3.1 to 7.99 mm, f/1.35 to 1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.15  # no value depends on it

POSITIONS = {  # d7, d8, d17
    1: (15.39, 5.47, 0.86),
    2: (5.34, 3.27, 3.21),
    3: (0.5, 0.5, 7.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.000310073, -2.90664e-07, -3.26296e-09, -3.3017e-10),
    10: (0.0, 0.00049948, 6.47974e-07, 1.03739e-08, 1.02358e-09),
    17: (0.0, 4.37463e-05, 4.57821e-06, -1.26918e-07, 2.53399e-09),
}  # fmt: skip


def rows(d7, d8, d17):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (25.087, 0.85, 1.816),  # 1
        (10.35, 3.32, None),
        (61.431, 0.8, 1.43875),
        (7.23, 4.52, None),
        (-14.545, 0.8, 1.43875),  # 5
        (12.935, 6.0, 1.801),
        (403.897, d7, None),
        (0.0, d8, None),
        (7.343, 4.5, 1.497),
        (-13.06, 0.3, None),  # 10
        (161.361, 0.8, 1.757),
        (7.638, 0.6, None),
        (9.259, 3.5, 1.59522),
        (-10.043, 0.31, None),
        (-12.877, 0.8, 1.6134),  # 15
        (5.281, 4.5, 1.59522),
        (-19.943, d17, None),
        (0.0, 2.78, 1.51633),
        (0.0, 3.4, None),
        (0.0, 0.5, None),  # 20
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
