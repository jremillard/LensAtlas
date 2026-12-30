"""Zoom lens, 8 elements, 5.9 to 28.525 mm, f/2.8 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d14, d16, d20
    1: (34.95, 3.84, 5.12, 1.01762),
    2: (9.91, 11.2, 6.76, 1.022045),
    3: (2.6, 36.06, 0.52, 1.037161),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.595, 8.57632e-06, 2.89918e-08, 1.2017e-09, -2.23755e-11),
    8: (-2.293, 5.18474e-05, -3.33636e-07, -1.97514e-09, 0.0),
    13: (-0.059, 9.11545e-08, 8.13085e-07, -1.6081e-10, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (23.444, 1.2, 1.6393),  # 1
        (15.5, 3.6, None),
        (35.523, 1.3, 1.7432),
        (8.249, 3.89, None),
        (13.662, 2.8, 1.84666),  # 5
        (22.847, d6, None),
        (0.0, 0.8, None),
        (14.631, 1.4, 1.7725),
        (34.012, 0.1, None),
        (10.239, 3.19, 1.7725),  # 10
        (26.955, 1.83, 1.84666),
        (7.358, 1.71, None),
        (36.6, 3.14, 1.58313),
        (-21.35, d14, None),
        (16.805, 2.7, 1.497),  # 15
        (-153.231, d16, None),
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
