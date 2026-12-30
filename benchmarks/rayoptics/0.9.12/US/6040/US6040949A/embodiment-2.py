"""Zoom lens, 4 elements, 2.9 to 7.1 mm, f/2.9 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.15  # no value depends on it

POSITIONS = {  # d2, d4, d9
    1: (18.6987, 1.9525, 3.064708),
    2: (11.0862, 11.0796, 1.549087),
    3: (9.2211, 11.4282, 3.065669),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.699242, -0.0062188, 0.00060058, -1.9298e-05, 2.502e-07),
    2: (-0.340487, -0.0093008, 0.0, 3.2687e-05, 8.4709e-06),
    3: (-5.939529, -0.00010246, 5.4772e-05, -4.0461e-06, 9.4945e-08),
}  # fmt: skip


def rows(d2, d4, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (12.6485, 1.2, 1.49023),  # 1
        (2.5308, d2, None),
        (10.7056, 2.7187, 1.49023),
        (-8.6626, d4, None),
        (6.4854, 3.4, 1.62299),  # 5
        (-6.1834, 0.95, 1.84667),
        (12.7245, 2.0, None),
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
