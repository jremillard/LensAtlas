"""Zoom lens for a compact camera, 7 elements, 39 to 141 mm, f/4.21 to 11.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (2.0, 17.9784, 8.0035),
    2: (13.603, 8.6935, 30.1522),
    3: (20.8991, 4.4959, 49.3249),
    4: (25.611, 1.3, 75.7899),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.8467, 3.37741e-05, -7.14968e-07, 4.16856e-08, -9.59376e-10),
    11: (-10.0, 1.46141e-05, -2.41367e-08, 3.45157e-10, 4.52606e-13),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-38.1462, 0.9, 1.8061),  # 1
        (-71.8252, 0.1, None),
        (38.067, 2.25, 1.48749),
        (-63.4307, d4, None),
        (0.0, 2.0, None),  # 5
        (-13.687, 2.6, 1.48749),
        (39.4587, 0.25, None),
        (14.9555, 3.0, 1.834),
        (8.6443, 3.35, 1.60602),
        (-15.4581, d10, None),  # 10
        (-45.113, 2.05, 1.82027),
        (-34.5223, 3.8, None),
        (-14.8782, 1.0, 1.618),
        (475.6232, d14, None),  # 14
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
