"""Projection television lens with plastic aspheres, 11.74 mm F/3, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.59  # no value depends on it
DISTANCE = 658.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-97.93349, 3.794564e-05, -9.418119e-08, 1.419512e-10, -7.244458e-14, -1.664242e-17, 4.158138e-20),
    2: (100.0007, 3.809485e-05, -1.332728e-07, 2.485224e-10, -1.759275e-13, -2.03323e-19, 3.416992e-20),
    17: (-99.66243, 1.159277e-05, -1.912386e-07, -5.113205e-10, 3.327714e-12, -8.378437e-15, 1.259487e-17),
    18: (-26.54997, 8.451771e-06, -1.043664e-07, -8.103108e-10, 3.984874e-12, -7.928243e-15, 8.637377e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1711.618, 3.147535, 1.489992),  # 1
    (1553.54, 0.2690544, None),
    (38.58173, 1.500396, 1.8042),
    (19.3963, 11.15668, None),
    (-187.8675, 3.871242, 1.639999),  # 5
    (37.25129, 13.8697, None),
    (263.9815, 13.00113, 1.804),
    (-326.625, 22.6207, None),
    (33.12989, 2.819631, 1.805177),
    (480.4245, 2.788473, None),  # 10
    (0.0, 16.41939, None),
    (-27.81725, 1.538833, 1.92286),
    (21.99634, 7.294133, 1.799516),
    (-53.39774, 3.8731, None),
    (42.75749, 5.381131, 1.799516),  # 15
    (-51.95336, 0.2497059, None),
    (85.09905, 1.494431, 1.489992),
    (-1041.653, 5.0, None),
    (0.0, 26.0, 1.5168),
    (0.0, 3.0, None),  # 20
    (0.0, 2.74, 1.471693),
    (0.0, 1.570455, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
