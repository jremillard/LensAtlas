"""Zoom lens, 12 elements, 8.92 to 26.74 mm, f/2.86 to 3.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d22
    1: (1.0, 13.13, 5.65, 0.0, 4.090181),
    2: (12.09, 2.04, 2.69, 2.96, 4.101238),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.0612322, -9.435711e-05, -1.34965e-06, 2.332748e-08, -2.481641e-10),
    19: (-0.2569009, -8.012595e-05, 2.873836e-07, -1.251052e-08, 1.402755e-10),
}  # fmt: skip


def rows(d5, d10, d15, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (68.445, 1.5, 1.84665),  # 1
        (28.354, 5.08, 1.71299),
        (-1096.83, 0.1, None),
        (26.856, 3.35, 1.816),
        (81.531, d5, None),  # 5
        (267.108, 1.0, 1.834),
        (8.388, 3.64, None),
        (-21.711, 1.0, 1.5168),
        (9.626, 3.03, 1.84665),
        (39.06, d10, None),  # 10
        (0.0, 1.68, None),
        (10.7411, 2.3, 1.8061),
        (-43.694, 1.2, None),
        (-105.268, 0.7, 1.76182),
        (11.86, d15, None),  # 15
        (19.767, 0.7, 1.84665),
        (10.096, 2.96, 1.64),
        (-154.464, 1.89, None),
        (27.933, 2.12, 1.5938),
        (-31.241, d20, None),  # 20
        (0.0, 13.9, 1.5168),
        (0.0, d22, None),  # 22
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
out["fg2"] = None  # this program cannot calculate it
out["fg3"] = None  # this program cannot calculate it
out["fg4"] = None  # this program cannot calculate it
print(json.dumps(out))
