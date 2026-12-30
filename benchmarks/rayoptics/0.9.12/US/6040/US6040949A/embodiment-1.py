"""Zoom lens, 4 elements, 2.876 to 5.316 mm, f/2.88 to 5.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.14  # no value depends on it

POSITIONS = {  # d2, d4, d9
    1: (13.0662, 1.3312, 2.583915),
    2: (8.9158, 5.8626, 2.215757),
    3: (7.6056, 6.8048, 2.597625),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.519965, 0.00076154, 2.5363e-05, 7.9919e-09, 1.73e-12),
    3: (-5.939529, 0.000728, -5.504e-06, -4.9095e-08, -2.21e-11),
}  # fmt: skip


def rows(d2, d4, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (34.9297, 1.2, 1.49023),  # 1
        (2.9621, d2, None),
        (8.2617, 2.7187, 1.49023),
        (-8.0046, d4, None),
        (8.0488, 3.0, 1.62299),  # 5
        (-4.4082, 0.9375, 1.84667),
        (-39.2988, 2.0, None),
        (0.0, 0.55, 1.51633),
        (0.0, d9, None),  # 9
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
