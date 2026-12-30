"""Zoom lens, 13 elements, 36.2 to 130.5 mm, f/4.57 to 7.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d19, d24
    1: (2.5, 17.338, 8.718391),
    2: (12.828, 9.335, 28.71902),
    3: (25.425, 1.911, 47.13331),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (0.0, -0.00016191, -5.3868e-07, -2.3356e-08, 1.8726e-11, 1.4335e-12),
    20: (0.0, 6.294e-05, 1.2447e-07, 3.9834e-10, -9.9231e-12, 2.3279e-13),
}  # fmt: skip


def rows(d6, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (83.293, 1.5, 1.84666),  # 1
        (43.567, 0.699, None),
        (51.667, 3.8, 1.5168),
        (-101.16, 0.15, None),
        (23.493, 3.5, 1.5168),  # 5
        (47.853, d6, None),
        (-419.822, 1.35, 1.67339),
        (-13.514, 1.082, 1.7545),
        (9.07, 1.936, None),
        (13.712, 1.43, 1.75),  # 10
        (42.955, 4.316, None),
        (368.362, 1.961, 1.4914),
        (-20.832, 0.595, None),
        (-44.498, 1.0, 1.84666),
        (22.38, 1.007, None),  # 15
        (28.282, 1.8, 1.5168),
        (-28.614, 0.1, None),
        (-311.955, 2.2, 1.5168),
        (-10.936, d19, None),
        (-46.401, 2.7, 1.4914),  # 20
        (-21.276, 3.541, None),
        (-11.681, 1.3, 1.7725),
        (35.714, 4.0, 1.75),
        (-89.859, d24, None),  # 24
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
