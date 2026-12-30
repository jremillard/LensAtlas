"""Zoom lens, 8 elements, 1 to 3 mm, f/2.83 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d7, d14, d16, d18
    1: (2.63, 0.96, 0.81, 0.54, 0.168677),
    2: (0.68, 0.64, 2.08, 0.31, 0.175922),
    3: (0.25, 0.13, 3.45, 0.06, 0.183435),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.027499, -0.0195531, -0.00969365, -0.00649331),
    8: (0.0, -0.0332754, 0.00856558, 0.0, 0.0),
    15: (0.0, -0.0396875, 0.0256906, -0.0701192, 0.056628),
}  # fmt: skip


def rows(d6, d7, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (11.529, 0.22, 1.6747),  # 1
        (1.471, 0.27, None),
        (3.362, 0.13, 1.743997),
        (1.78, 0.23, None),
        (1.981, 0.3, 1.84666),  # 5
        (3.928, d6, None),
        (0.0, d7, None),
        (1.31, 0.5, 1.6935),
        (-3.193, 0.05, None),
        (-2.314, 0.17, 1.567322),  # 10
        (1.231, 0.19, None),
        (5.688, 0.12, 1.84666),
        (1.62, 0.5, 1.772499),
        (-2.796, d14, None),
        (3.786, 0.33, 1.58313),  # 15
        (-23.999, d16, None),
        (0.0, 0.72, 1.51633),
        (0.0, d18, None),  # 18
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
