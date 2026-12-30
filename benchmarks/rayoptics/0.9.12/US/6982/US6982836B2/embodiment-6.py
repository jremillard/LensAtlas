"""Zoom lens, 12 elements, 5.9 to 56 mm, f/2.8 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d12, d15, d20, d22
    1: (0.81, 21.95, 13.15, 0.8, 4.38),
    2: (12.75, 10.01, 9.49, 4.46, 4.38),
    3: (20.86, 1.9, 12.72, 1.23, 4.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, -1.5179e-05, 3.8697e-06, -1.3785e-07, 1.893e-09),
    13: (-1.0, 2.8326e-05, 1.8229e-06, -6.449e-08, 0.0),
    16: (-1.0, -6.435e-05, 3.4702e-07, -1.3361e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d15, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (48.381, 1.4, 1.84666),  # 1
        (26.352, 5.74, 1.48749),
        (-180.593, 0.1, None),
        (25.617, 3.99, 1.734),
        (107.123, d5, None),  # 5
        (42.541, 1.0, 1.8502),
        (7.356, 2.79, None),
        (-11.5, 2.44, 1.80518),
        (-5.61, 0.9, 1.883),
        (36.083, 0.1, None),  # 10
        (24.415, 1.99, 1.76182),
        (-26.626, d12, None),
        (12.371, 2.65, 1.497),
        (-8.487, 1.0, 1.56732),
        (-364.165, d15, None),  # 15
        (14.782, 2.45, 1.58913),
        (-51.567, 6.66, None),
        (14.841, 1.0, 1.84666),
        (6.433, 3.0, 1.51742),
        (30.641, d20, None),  # 20
        (0.0, 1.7, 1.51633),
        (0.0, d22, None),  # 22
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
