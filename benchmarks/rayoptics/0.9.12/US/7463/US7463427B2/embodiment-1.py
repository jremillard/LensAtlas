"""Zoom lens, 11 elements, 1 to 5.4 mm, f/1.85 to 2.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d9, d14, d17, d20
    1: (0.156, 2.78, 1.25, 2.231),
    2: (2.108, 0.829, 0.597, 2.884),
    3: (2.677, 0.26, 0.898, 2.583),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -0.007793, -0.008078, -0.0008211),
    17: (0.0, 0.006459, -0.008733, -0.0008647),
    20: (0.0, 0.01245, 0.0008698, -0.0008647),
}  # fmt: skip


def rows(d9, d14, d17, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-20.136, 0.313, 1.883),  # 1
        (6.978, 0.587, None),
        (0.0, 2.577, 1.83481),
        (-6.794, 0.078, None),
        (9.228, 0.215, 1.92286),  # 5
        (3.996, 0.785, 1.5168),
        (59.327, 0.078, None),
        (3.907, 0.625, 1.83481),
        (68.355, d9, None),
        (8.681, 0.176, 1.883),  # 10
        (1.765, 0.489, None),
        (-1.856, 0.156, 1.883),
        (1.728, 0.479, 1.92286),
        (-9.711, d14, None),
        (0.0, 0.692, None),  # 15
        (2.762, 0.794, 1.5168),
        (-21.701, d17, None),
        (2.823, 0.156, 1.92286),
        (1.698, 1.11, 1.5168),
        (-3.111, d20, None),  # 20
        (0.0, 0.809, 1.5168),
        (0.0, 0.313, None),  # 22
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
