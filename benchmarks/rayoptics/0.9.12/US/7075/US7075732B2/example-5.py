"""Zoom lens, 8 elements, 5.845 to 28.549 mm, f/2.8 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.29  # no value depends on it

POSITIONS = {  # d6, d14, d16, d20
    1: (33.92, 3.21, 5.73, 1.021519),
    2: (10.03, 12.0, 6.16, 1.033878),
    3: (0.76, 34.73, 2.6, 1.072728),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.606, 5.96675e-06, -5.12154e-10, 1.15133e-09, -2.2129e-11),
    8: (-2.476, 4.45482e-05, -4.22739e-07, -1.96055e-09, 0.0),
    13: (-0.199, 8.9536e-06, 7.49249e-07, 3.59024e-10, 0.0),
    16: (0.0, 1.54951e-05, -4.9131e-07, 1.39082e-11, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (26.139, 1.2, 1.7432),  # 1
        (14.2, 3.3, None),
        (26.285, 1.3, 1.7432),
        (8.448, 3.66, None),
        (13.75, 3.39, 1.84666),  # 5
        (23.17, d6, None),
        (0.0, 0.8, None),
        (15.165, 1.72, 1.788),
        (33.388, 0.1, None),
        (9.515, 2.96, 1.7432),  # 10
        (26.822, 1.58, 1.84666),
        (7.283, 1.63, None),
        (35.704, 3.1, 1.58313),
        (-19.396, d14, None),
        (18.643, 2.7, 1.497),  # 15
        (-371.719, d16, None),
        (0.0, 1.3, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.5, 1.51633),
        (0.0, d20, None),  # 20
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
