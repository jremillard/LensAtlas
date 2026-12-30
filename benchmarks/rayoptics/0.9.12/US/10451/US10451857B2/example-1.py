"""Projection zoom lens, 14 elements, 13 to 19.6 mm, f/2.55 to 3.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.65  # no value depends on it

POSITIONS = {  # d6, d13, d15, d20, d27
    1: (6.82, 10.8, 7.09, 1.0, 32.098),
    2: (9.28, 3.98, 4.74, 1.7, 38.046),
    3: (9.41, 0.85, 0.8, 2.41, 44.192),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 8.3242e-05, -1.6077e-07, 2.3526e-10, 3.8179e-15, -4.4307e-16, 5.3461e-19, -1.5575e-22),
    4: (0.0, 7.7677e-05, -8.0673e-08, -1.1834e-10, 6.8269e-13, 7.5274e-16, -5.5343e-18, 5.8313e-21),
    26: (0.0, -5.031e-06, 6.134e-08, 9.6894e-11, 2.5985e-12, 0.0, 0.0, 0.0),
    27: (0.0, 2.1371e-05, 1.2977e-07, -9.0695e-10, 8.9458e-12, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d20, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (44.406, 2.3, 1.834),  # 1
        (26.856, 6.95, None),
        (-42.177, 4.0, 1.53159),
        (-72.074, 4.67, None),
        (172.742, 2.0, 1.84666),  # 5
        (29.498, d6, None),
        (60.448, 6.79, 1.74077),
        (-47.004, 0.4, None),
        (-97.889, 1.5, 1.497),
        (19.566, 6.48, None),  # 10
        (-49.086, 6.0, 1.64769),
        (-16.57, 1.8, 1.7725),
        (-88.107, d13, None),
        (90.521, 5.85, 1.72),
        (-192.114, d15, None),  # 15
        (31.766, 3.55, 1.6935),
        (92.11, 11.32, None),
        (18.225, 4.55, 1.497),
        (-182.965, 0.3, None),
        (0.0, d20, None),  # 20
        (145.815, 1.5, 1.834),
        (11.093, 4.6, 1.48749),
        (-248.139, 2.68, None),
        (-14.885, 1.6, 1.8061),
        (-28.426, 0.3, None),  # 25
        (73.512, 4.52, 1.48749),
        (-17.082, d27, None),
        (0.0, 1.0, 1.5168),
        (0.0, 0.0, None),  # 29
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
