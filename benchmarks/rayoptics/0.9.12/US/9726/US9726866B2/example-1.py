"""Zoom lens, 12 elements, 3.78 to 74.43 mm, f/1.85 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.19  # no value depends on it

POSITIONS = {  # d5, d13, d14, d20, d23, d25
    1: (0.94, 29.83, 7.64, 4.84, 7.04, 1.031078),
    2: (23.29, 7.48, 2.85, 4.12, 12.55, 1.077099),
    3: (28.88, 1.9, 2.85, 9.28, 7.39, 1.039001),
}

ASPHERES = {  # surface: K, A4, A6
    15: (-1.03637, 5.15644e-05, 8.02003e-08),
    19: (-0.732904, -2.11685e-05, 5.90416e-07),
}  # fmt: skip


def rows(d5, d13, d14, d20, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (78.363, 1.55, 1.85478),  # 1
        (30.86, 6.28, 1.59282),
        (-308.803, 0.2, None),
        (30.208, 3.59, 1.83481),
        (100.485, d5, None),  # 5
        (248.972, 0.8, 1.91082),
        (7.731, 3.28, None),
        (-42.97, 0.65, 1.83481),
        (30.582, 1.39, None),
        (-21.227, 0.6, 1.83481),  # 10
        (-394.864, 0.17, None),
        (29.903, 2.14, 1.95906),
        (-40.022, d13, None),
        (0.0, d14, None),
        (9.641, 3.17, 1.58313),  # 15
        (-195.002, 4.23, None),
        (33.596, 0.6, 2.001),
        (8.88, 0.44, None),
        (12.155, 2.19, 1.55332),
        (-164.942, d20, None),  # 20
        (13.336, 3.19, 1.63654),
        (-17.04, 0.6, 1.84656),
        (-55.163, d23, None),
        (0.0, 1.97, 1.51633),
        (0.0, d25, None),  # 25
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
