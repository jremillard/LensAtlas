"""Zoom lens, 6 elements, 4.76 to 16.76 mm, f/3.33 to 5.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (15.78, 2.78, 5.811864),
    2: (6.63, 8.38, 5.384191),
    3: (0.6, 17.88, 5.836924),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.720987, -0.000388747, 7.58009e-06, -8.06162e-07, 3.16173e-08, -3.99973e-10),
    3: (-0.566975, -5.56062e-05, 2.02631e-06, -4.35377e-07, 2.01018e-08, -2.67211e-10),
    6: (-0.563503, 0.000175494, 4.60266e-05, -3.29099e-06, -5.57532e-07, 1.26177e-07),
    9: (0.0, -0.000528657, 3.31108e-05, -0.000113103, 4.23084e-05, -5.54498e-06),
    11: (0.0, 0.000318445, -1.71912e-05, -1.86734e-06, 1.15958e-07, -2.13155e-09),
    12: (0.0, 0.000863194, -6.45017e-05, 1.03865e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (314.449, 1.1, 1.8047),  # 1
        (5.283, 1.671, None),
        (9.276, 1.972, 1.9972),
        (22.774, d4, None),
        (0.0, 0.0, None),  # 5
        (4.44, 2.272, 1.8047),
        (-7.938, 0.4, 1.7552),
        (3.865, 0.721, None),
        (13.259, 1.012, 1.52996),
        (-20.207, d10, None),  # 10
        (18.741, 1.693, 1.66547),
        (-29.692, d12, None),  # 12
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
