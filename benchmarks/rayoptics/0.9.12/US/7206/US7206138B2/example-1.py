"""Zoom lens, 7 elements, 5.96 to 17.2 mm, f/2.95 to 5.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d12, d14
    1: (17.21, 4.16, 2.97),
    2: (7.82, 8.62, 3.01),
    3: (1.99, 15.98, 3.51),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (7.0, -0.000691, -2.17e-05, -1.16e-06),
    9: (-1.1993, -0.000321, -1.74e-05, -5.19e-07),
    14: (0.0, 0.000417, -1.2e-05, 3.33e-07),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (21.592, 1.0, 1.8044),  # 1
        (7.204, 2.7, None),
        (-60.57, 0.95, 1.741),
        (18.46, 0.15, None),
        (11.096, 2.56, 1.76182),  # 5
        (74.31, d6, None),
        (0.0, 0.65, None),
        (16.5505, 2.99, 1.58313),
        (-13.6253, 0.15, None),
        (6.991, 2.81, 1.7859),  # 10
        (-10.484, 0.8, 1.71736),
        (3.968, d12, None),
        (-124.776, 2.19, 1.52542),
        (-9.2341, d14, None),
        (0.0, 0.79, 1.54771),  # 15
        (0.0, 0.78, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.8, None),  # 18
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
