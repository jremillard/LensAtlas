"""Zoom lens, 9 elements, 5.07 to 17.39 mm, f/3.30 to 5.10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.25  # no value depends on it

POSITIONS = {  # d7, d15, d17
    1: (16.56, 3.25, 3.91),
    2: (8.92, 2.93, 11.86),
    3: (1.97, 16.23, 5.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.000165289, -4.88389e-06, -2.3291e-08, 8.96908e-10, -1.50387e-10),
    9: (0.0, -0.000297053, -1.26024e-05, 6.30126e-07, -3.04937e-08, 0.0),
    10: (0.0, 2.22265e-05, -6.38515e-06, 2.1512e-07, -1.62773e-08, 0.0),
    18: (0.0, -0.000893052, 7.24554e-05, -2.87069e-06, 2.33783e-08, 0.0),
    19: (0.0, -0.00199543, 0.000291865, -1.65663e-05, 3.97965e-07, -3.65767e-09),
}  # fmt: skip


def rows(d7, d15, d17):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (37.232, 1.0, 1.85135),  # 1
        (6.345, 3.08, None),
        (0.0, 7.8, 1.83481),
        (0.0, 0.2, None),
        (-1122.538, 0.66, 1.497),  # 5
        (10.192, 1.7, 1.90366),
        (29.093, d7, None),
        (0.0, 0.75, None),
        (11.448, 3.19, 1.59201),
        (-14.103, 0.1, None),  # 10
        (7.659, 2.0, 1.72916),
        (-47.547, 0.1, None),
        (-288.469, 1.51, 1.883),
        (-10.239, 0.66, 1.90366),
        (4.484, d15, None),  # 15
        (36.59, 0.7, 1.804),
        (14.378, d17, None),
        (10.143, 3.55, 1.58913),
        (-13.943, 0.5, None),
        (0.0, 0.5, 1.54771),  # 20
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
