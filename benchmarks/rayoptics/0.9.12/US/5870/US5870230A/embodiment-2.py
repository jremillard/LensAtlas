"""Zoom lens, 13 elements, 36 to 102 mm, f/3.6 to 4.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20, d26
    1: (-4.9, 14.488, 4.7, 36.76622),
    2: (5.498, 6.683, 2.107, 47.0283),
    3: (12.043, 1.36, 0.886, 53.44756),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    24: (0.0, -6.5989e-05, -6.4604e-08, -6.4909e-09, 1.1842e-10, -8.316e-13),
}  # fmt: skip


def rows(d6, d14, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (115.469, 2.1, 1.84666),  # 1
        (44.489, 7.35, 1.67),
        (-343.699, 0.1, None),
        (29.399, 3.25, 1.6968),
        (50.429, 5.75, None),  # 5
        (0.0, d6, None),
        (67.068, 1.15, 1.7725),
        (14.318, 3.95, None),
        (-684.36, 1.1, 1.67),
        (36.228, 0.28, None),  # 10
        (19.738, 2.6, 1.84666),
        (111.064, 1.62, None),
        (-29.167, 1.1, 1.58913),
        (70.766, d14, None),
        (0.0, 1.0, None),  # 15
        (24.604, 3.15, 1.67),
        (-71.587, 0.15, None),
        (36.391, 6.0, 1.5168),
        (-15.033, 2.5, 1.80741),
        (91.766, d20, None),  # 20
        (59.139, 3.0, 1.72),
        (-22.069, 0.4, None),
        (0.0, 3.21, None),
        (-25.829, 0.035, 1.5179),
        (-22.819, 1.8, 1.805),  # 25
        (438.4, d26, None),  # 26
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
