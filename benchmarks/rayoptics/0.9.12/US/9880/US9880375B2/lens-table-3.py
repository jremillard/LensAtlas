"""Zoom lens, 9 elements, 3.1 to 7.99 mm, f/1.26 to 1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.15  # no value depends on it

POSITIONS = {  # d5, d6, d16
    1: (15.79, 6.84, 0.5),
    2: (6.56, 2.74, 2.4),
    3: (0.5, 0.5, 5.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 3.96735e-05, -8.3443e-08, 1.24422e-08, 0.0),
    7: (0.0, -0.000234818, -1.72668e-07, 1.76004e-08, 1.58866e-09),
    8: (0.0, 0.000214493, 2.01999e-06, -3.7424e-08, 3.32619e-09),
    16: (0.0, 0.000241012, 2.48282e-06, 6.17452e-08, -6.56441e-09),
}  # fmt: skip


def rows(d5, d6, d16):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (76.23, 0.85, 1.816),  # 1
        (7.809, 5.74, None),
        (-14.763, 0.8, 1.43875),
        (10.048, 7.5, 1.72047),
        (411.189, d5, None),  # 5
        (0.0, d6, None),
        (11.722, 3.2, 1.497),
        (-13.208, 0.15, None),
        (28.84, 2.7, 1.497),
        (-13.831, 0.8, 1.757),  # 10
        (12.765, 0.4, None),
        (14.395, 3.5, 1.59522),
        (-9.848, 0.15, None),
        (212.958, 0.8, 1.6134),
        (4.755, 4.5, 1.59522),  # 15
        (33.776, d16, None),
        (0.0, 2.78, 1.51633),
        (0.0, 2.5, None),
        (0.0, 0.5, None),  # 19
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
