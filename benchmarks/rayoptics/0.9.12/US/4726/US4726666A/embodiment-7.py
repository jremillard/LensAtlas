"""Zoom lens for a 35 mm camera, 8 elements, 36.21 to 68 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (30.0, 38.29),
    2: (11.8, 47.09),
    3: (1.0, 56.9),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    13: (3.21652, -4.3973e-05, -3.1275e-06, -1.9183e-07, -8.4332e-09, 8.9591e-11, 9.3258e-11, 1.8792e-11, 0.0, 6.1837e-13),
    14: (-138.155, 2.0441e-05, 1.75005e-06, 1.7328e-07, 2.02538e-08, 2.807e-09, 4.2797e-10, 6.5876e-11, 0.0, 1.37214e-12),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (188.148, 1.5, 1.72342),  # 1
        (30.153, 2.7, None),
        (58.962, 1.4, 1.8061),
        (28.402, 4.0, None),
        (30.721, 3.5, 1.7847),  # 5
        (85.465, d6, None),
        (18.469, 4.3, 1.58913),
        (453.029, 2.4, None),
        (15.966, 3.0, 1.58913),
        (26.084, 1.3, None),  # 10
        (420.323, 2.5, 1.80518),
        (14.719, 2.8, None),
        (18.365, 2.7, 1.567),
        (-67.124, 0.4, None),
        (-205.437, 1.0, 1.56732),  # 15
        (41.245, d16, None),  # 16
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
