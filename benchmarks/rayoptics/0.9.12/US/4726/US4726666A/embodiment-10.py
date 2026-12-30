"""Zoom lens for a 35 mm camera, 8 elements, 36.21 to 68.3 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (32.0, 37.64),
    2: (13.8, 45.41),
    3: (0.8, 55.89),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    15: (-2.70009, -6.89073e-07, -7.56256e-07, -1.64291e-07, -2.92319e-08, -4.19946e-09, -4.89686e-10, -4.41276e-11, -2.14513e-12, 2.53048e-13),
    16: (0.647182, 1.10009e-05, 3.10228e-08, -1.88608e-07, -3.49242e-08, -4.39969e-09, -4.18323e-10, -3.0436e-11, -7.3442e-13, 3.1459e-13),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (103.436, 1.4, 1.72),  # 1
        (27.458, 2.4, None),
        (41.297, 1.4, 1.7725),
        (28.486, 5.0, None),
        (28.107, 3.8, 1.7847),  # 5
        (44.853, d6, None),
        (21.42, 4.0, 1.60311),
        (271.015, 2.6, None),
        (18.748, 3.6, 1.60311),
        (52.026, 0.7, None),  # 10
        (200.265, 5.5, 1.80518),
        (15.626, 2.8, None),
        (-25.19, 1.5, 1.7725),
        (-27.423, 0.5, None),
        (25.729, 2.0, 1.6727),  # 15
        (84.088, d16, None),  # 16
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
