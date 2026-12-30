"""Zoom lens, 6 elements, 3.8 to 10.7 mm, f/2.8 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.19  # no value depends on it

POSITIONS = {  # d6, d10, d12
    1: (5.036, 1.224, 2.218),
    2: (1.659, 5.902, 1.077),
    3: (0.5, 8.84, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.00182, -0.000208, -2.14e-05, -4.88e-07),
    10: (0.0, 0.00991, 0.000455, 0.000267, -2.94e-05),
    12: (0.0, 0.00224, -0.000237, 1.61e-05, -5.2e-07),
}  # fmt: skip


def rows(d6, d10, d12):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (8.783, 0.5, 1.7545),  # 1
        (3.794, 1.598, None),
        (-52.859, 0.5, 1.7545),
        (7.987, 0.1, None),
        (5.381, 1.058, 1.7985),  # 5
        (14.015, d6, None),
        (0.0, 0.1, None),
        (3.948, 2.034, 1.85),
        (-2.663, 2.0, 1.72176),
        (5.014, d10, None),  # 10
        (440.397, 1.271, 1.80518),
        (-8.752, d12, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.5, None),  # 14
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
