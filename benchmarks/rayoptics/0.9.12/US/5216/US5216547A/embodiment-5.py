"""Zoom lens, 7 elements, 36.22 to 67.55 mm, f/4.7 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (3.467, 9.543, 10.347861),
    2: (7.609, 5.401, 20.096553),
    3: (11.065, 1.945, 32.980904),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 9.3664e-05, -5.1245e-07, 1.2176e-08),
    14: (0.0, 9.0205e-05, 1.7243e-08, 3.6974e-10),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (12.805, 1.2, 1.80518),  # 1
        (10.18, 0.5, None),
        (10.15, 3.62, 1.48749),
        (28.638, d4, None),
        (0.0, 2.1, None),  # 5
        (-8.094, 1.0, 1.7859),
        (-10.815, 1.12, None),
        (-25.05, 1.6, 1.48749),
        (-12.081, 0.2, None),
        (-93.749, 2.21, 1.50137),  # 10
        (-14.745, d11, None),
        (-17.691, 1.4, 1.48749),
        (-22.027, 1.34, None),
        (-15.635, 1.7, 1.51633),
        (131.887, d15, None),  # 15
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
