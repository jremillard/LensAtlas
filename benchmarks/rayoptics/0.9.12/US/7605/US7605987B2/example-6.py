"""Zoom lens, 10 elements, 6.62 to 45.68 mm, f/3.33 to 5.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d11, d17, d19
    1: (0.52, 15.98, 4.62, 5.19),
    2: (6.32, 8.04, 10.07, 5.9),
    3: (11.33, 0.86, 15.39, 3.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 3.09667e-05, -1.81441e-08, -7.60813e-10, 7.49426e-12, 0.0),
    5: (0.0, 0.000466246, -7.42642e-06, 1.84217e-07, -1.81602e-09, 0.0),
    13: (0.0, -0.000838825, -1.18444e-05, -2.04327e-06, 1.1999e-07, 0.0),
    14: (0.0, 0.000465722, 9.18166e-06, -2.98004e-06, 3.08947e-07, 0.0),
    18: (0.0, 8.45223e-05, 1.71828e-05, -1.27264e-06, 5.17279e-08, -8.50832e-10),
}  # fmt: skip


def rows(d4, d11, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (28.0, 0.8, 1.94595),  # 1
        (19.012, 0.15, None),
        (16.116, 3.28, 1.6935),
        (-48.983, d4, None),
        (-20.896, 0.1, 1.52288),  # 5
        (-35.22, 0.75, 1.83481),
        (21.537, 1.44, None),
        (-15.02, 0.65, 1.883),
        (11.701, 0.7, None),
        (17.256, 1.76, 1.94595),  # 10
        (-76.194, d11, None),
        (0.0, 0.3, None),
        (4.805, 2.44, 1.58913),
        (-23.494, 0.15, None),
        (6.157, 1.12, 1.48749),  # 15
        (7.544, 0.45, 2.00069),
        (3.458, d17, None),
        (17.573, 2.5, 1.52542),
        (-21.811, d19, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 23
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
