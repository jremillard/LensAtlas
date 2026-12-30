"""Zoom lens, 5 elements, 36.01 to 68.2 mm, f/5.28 to 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (12.02, 7.84713),
    2: (6.84, 21.533461),
    3: (3.3, 39.246308),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.7913, -8.9498e-05, -9.3542e-07, -8.81e-09, -9.37359e-11, 0.0),
    2: (9.0873, -8.1944e-05, -1.8885e-06, 1.0263e-08, -1.4367e-10, 0.0),
    4: (2.663, 1.944e-06, 1.3766e-06, -2.6583e-08, -7.0074e-11, 0.0),
    7: (150.85, 0.00013695, 1.7691e-06, -1.7411e-08, 2.0501e-10, -2.0516e-13),
    8: (-1035.1, -9.1505e-06, 2.5656e-06, -2.458e-08, 1.4796e-10, 7.2149e-13),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (16.543, 2.3, 1.497),  # 1
        (29.724, 0.5, None),
        (42.874, 1.5, 1.583),
        (15.582, 8.41, None),
        (40.583, 2.2, 1.48749),  # 5
        (-14.031, d6, None),
        (-110.943, 2.2, 1.497),
        (-112.992, 6.01, None),
        (-9.884, 1.5, 1.72),
        (-22.579, d10, None),  # 10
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
