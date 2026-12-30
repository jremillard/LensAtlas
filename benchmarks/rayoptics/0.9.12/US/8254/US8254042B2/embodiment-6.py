"""Zoom lens with dome replacement lens of glass, 12 elements, 3.42 to 123 mm, f/1.65 to 4.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.17  # no value depends on it

POSITIONS = {  # d9, d14, d17, d22, d27
    1: (0.53, 26.24, 12.25, 11.73, 0.994697),
    2: (20.67, 6.1, 8.08, 15.9, 0.986472),
    3: (25.82, 0.94, 20.78, 3.2, 1.003606),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-0.8615, -0.000166, 0.0, 0.0, 0.0),
    17: (-72470.0, -0.0001476, 8.375e-07, 0.0, 0.0),
    18: (-1.725, -1.778e-05, 9.327e-08, 6.544e-10, -1.978e-11),
    19: (15.6, 6.979e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d14, d17, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (67.5, 2.0, 1.51633),  # 1
        (65.5, 2.5, None),
        (93.082, 1.7, 1.84666),
        (37.754, 5.01, 1.51633),
        (-1064.85, 0.2, None),  # 5
        (39.488, 3.58, 1.51633),
        (477.037, 0.2, None),
        (25.639, 2.83, 1.6968),
        (56.001, d9, None),
        (50.079, 0.7, 2.0006),  # 10
        (5.922, 3.46, None),
        (-19.963, 0.6, 1.62299),
        (7.191, 2.8, 1.92286),
        (43.93, d14, None),
        (0.0, 1.07, None),  # 15
        (51.417, 2.7, 1.58313),
        (-878.094, d17, None),
        (15.349, 2.82, 1.58313),
        (-48.1, 0.33, None),
        (238.502, 0.6, 1.84666),  # 20
        (14.264, 3.52, 1.60311),
        (-17.953, d22, None),
        (0.0, 1.5, None),
        (0.0, 1.1, 1.544),
        (0.0, 0.4, None),  # 25
        (0.0, 0.7, 1.49),
        (0.0, d27, None),  # 27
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
