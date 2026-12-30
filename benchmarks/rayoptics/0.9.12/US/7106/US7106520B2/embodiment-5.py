"""Zoom lens, 12 elements, 16.4 to 43.7 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.82  # no value depends on it

POSITIONS = {  # d8, d13, d16, d21
    1: (43.83, 2.53, 15.4, 37.0),
    2: (25.95, 5.98, 11.96, 42.16),
    3: (12.61, 11.04, 6.89, 49.68),
    4: (4.67, 15.93, 2.0, 59.77),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-1.0, -2.4821e-05, -8.4918e-10, -1.326e-10),
    17: (-1.0, -1.5085e-05, -1.9983e-10, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (35.401, 1.65, 1.77149),  # 1
        (16.024, 9.67, None),
        (-758.886, 2.2, 1.69724),
        (26.392, 2.13, None),
        (39.256, 2.25, 1.52538),  # 5
        (33.421, 3.52, None),
        (85.863, 2.84, 1.80518),
        (-174.429, d8, None),
        (53.874, 3.37, 1.50486),
        (-48.009, 5.85, None),  # 10
        (32.799, 3.42, 1.48749),
        (-22.375, 1.3, 1.64498),
        (-87.145, d13, None),
        (-47.119, 2.19, 1.805),
        (-15.637, 1.2, 1.75001),  # 15
        (106.761, d16, None),
        (113.933, 3.94, 1.59759),
        (-28.72, 0.1, None),
        (-158.559, 1.2, 1.78817),
        (21.445, 5.35, 1.48749),  # 20
        (-50.586, d21, None),  # 21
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
