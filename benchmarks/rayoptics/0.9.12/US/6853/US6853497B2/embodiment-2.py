"""Zoom lens, 12 elements, 18.5 to 33.99 mm, f/4.3 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.93  # no value depends on it

POSITIONS = {  # d8, d11, d24
    1: (18.4, 8.41, 37.012859),
    2: (9.27, 5.14, 45.191434),
    3: (1.4, 1.4, 58.769782),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-1.0, -3.7647e-05, -2.7292e-08, -1.1154e-10),
}  # fmt: skip


def rows(d8, d11, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (42.781, 1.5, 1.7725),  # 1
        (15.57, 9.25, None),
        (113.619, 1.5, 1.804),
        (23.859, 2.55, None),
        (32.745, 2.2, 1.52538),  # 5
        (22.632, 2.95, None),
        (86.327, 3.8, 1.78472),
        (-85.217, d8, None),
        (24.077, 3.87, 1.53172),
        (-25.767, 1.5, 1.834),  # 10
        (-545.179, d11, None),
        (0.0, 1.7, None),
        (59.104, 2.49, 1.51742),
        (-32.967, 0.1, None),
        (30.948, 2.16, 1.51742),  # 15
        (265.45, 1.04, None),
        (-29.872, 1.5, 1.744),
        (-120.776, 8.22, None),
        (479.675, 1.5, 1.84666),
        (27.054, 1.67, None),  # 20
        (-229.357, 3.04, 1.51633),
        (-25.994, 0.1, None),
        (164.353, 3.0, 1.51633),
        (-48.886, d24, None),  # 24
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
