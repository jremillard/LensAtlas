"""Zoom lens, 13 elements, 1 to 9.79 mm, f/1.67 to 2.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d18, d22
    1: (0.14, 1.72, 1.12, 0.57, 0.5754653),
    2: (2.95, 0.41, 0.57, 1.12, 0.5729327),
    3: (3.49, 0.16, 1.26, 0.43, 0.5687625),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (2.07795, 0.168969, -0.094189, 0.381082, 3.02251, -5.25468),
    12: (-1.47258, 0.0110992, 0.00989745, 0.0039233, 0.00806045, 0.0),
    13: (-15.2663, -0.00844595, 0.0116641, 0.0210138, -0.000219755, 0.0),
    16: (-6.68992, 0.0381226, -0.0149467, 0.000861184, 0.000812508, -0.0103482),
}  # fmt: skip


def rows(d5, d10, d15, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (9.985, 0.25, 1.84666),  # 1
        (4.715, 1.33, 1.696797),
        (-43.068, 0.04, None),
        (3.699, 0.72, 1.696797),
        (7.666, d5, None),  # 5
        (4.936, 0.13, 1.882997),
        (0.984, 0.65, None),
        (-1.283, 0.29, 1.66532),
        (1.811, 0.34, 1.84666),
        (-16.418, d10, None),  # 10
        (0.0, 0.18, None),
        (1.341, 0.77, 1.583126),
        (-3.825, 0.04, None),
        (1.763, 0.14, 1.92286),
        (1.188, d15, None),  # 15
        (2.385, 0.58, 1.583126),
        (-1.984, 0.13, 1.92286),
        (-3.305, d18, None),
        (0.0, 0.42, 1.5168),
        (0.0, 0.17, 1.55232),  # 20
        (0.0, 0.2, 1.55671),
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
