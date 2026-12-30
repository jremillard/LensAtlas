"""Zoom lens, 8 elements, 29 to 77 mm, f/3.3 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d16
    1: (32.05, 44.74281),
    2: (18.44, 54.47604),
    3: (1.2, 87.22551),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -1.5075e-05, -2.9128e-08, 4.8383e-11, -3.7091e-13, 2.516e-16),
}  # fmt: skip


def rows(d8, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (47.844, 1.2, 1.70154),  # 1
        (18.707, 5.66, None),
        (39.07, 1.0, 1.6485),
        (20.897, 4.4, None),
        (33.504, 4.04, 1.78472),  # 5
        (101.702, 0.7, None),
        (147.257, 1.2, 1.52538),
        (63.661, d8, None),
        (31.958, 2.88, 1.61272),
        (-1198.558, 0.1, None),  # 10
        (21.794, 3.07, 1.61405),
        (85.23, 2.82, None),
        (-136.955, 6.93, 1.71736),
        (16.359, 1.08, None),
        (29.478, 5.0, 1.51742),  # 15
        (-35.372, d16, None),  # 16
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
