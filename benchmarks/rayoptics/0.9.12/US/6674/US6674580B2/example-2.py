"""Zoom lens, 13 elements, 1 to 9.52 mm, f/1.66 to 2.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d22
    1: (0.14, 1.42, 1.72, 0.53, 0.3930114),
    2: (2.28, 0.34, 1.08, 1.17, 0.3886573),
    3: (2.69, 0.14, 1.86, 0.39, 0.3630928),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-5.94087, -0.764728, 1.15668, 0.987489, -11.5001, -33.7181),
    12: (-5.97879, 0.0466179, -0.00448768, -0.00124657, -0.00275809, 0.0),
    13: (-2.19001, -0.0101764, 0.0189549, 0.00568239, -0.0101019, 0.0),
    17: (-3.43739, 0.0407514, -0.0222021, 0.0682069, 0.148043, -0.0922867),
}  # fmt: skip


def rows(d5, d10, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (6.938, 0.23, 1.84666),  # 1
        (3.633, 1.26, 1.51633),
        (-16.603, 0.03, None),
        (2.893, 0.78, 1.696797),
        (7.514, d5, None),  # 5
        (5.442, 0.12, 1.882997),
        (0.753, 0.41, None),
        (-1.0, 0.14, 1.66532),
        (1.125, 0.42, 1.84666),
        (-8.116, d10, None),  # 10
        (0.0, 0.17, None),
        (1.88, 0.75, 1.583126),
        (-2.087, 0.03, None),
        (5.484, 0.43, 1.712995),
        (-3.443, 0.12, 1.84666),  # 15
        (3.676, d16, None),
        (1.912, 0.49, 1.51633),
        (-6.717, d18, None),
        (0.0, 0.38, 1.5168),
        (0.0, 0.15, 1.55232),  # 20
        (0.0, 0.18, 1.55671),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
