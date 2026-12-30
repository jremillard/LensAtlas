"""Zoom lens, 12 elements, 29 to 101.28 mm, f/3.6 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d24
    1: (2.4, 10.97, 7.14, 38.013271),
    2: (14.05, 5.98, 3.72, 50.065703),
    3: (30.19, 1.19, 1.47, 62.090667),
}

ASPHERES = {  # surface: K, A4, A6, A8
    23: (-1.0, -4.869e-05, -9.213e-08, -2.98e-10),
}  # fmt: skip


def rows(d5, d13, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (185.763, 1.8, 1.84666),  # 1
        (74.251, 6.16, 1.60311),
        (-392.483, 0.1, None),
        (39.284, 5.15, 1.6968),
        (82.396, d5, None),  # 5
        (79.187, 1.5, 1.83481),
        (13.39, 5.01, None),
        (-27.945, 1.3, 1.804),
        (112.643, 0.1, None),
        (30.166, 4.53, 1.78472),  # 10
        (-24.553, 0.28, None),
        (-21.754, 1.3, 1.804),
        (400.451, d13, None),
        (0.0, 1.0, None),
        (46.313, 3.43, 1.51633),  # 15
        (-46.313, 0.1, None),
        (26.648, 3.74, 1.6228),
        (-97.031, 0.85, None),
        (-34.986, 1.5, 1.84666),
        (623.265, d20, None),  # 20
        (31.823, 4.4, 1.48749),
        (-31.823, 5.68, None),
        (-1000.0, 2.0, 1.6393),
        (42.561, d24, None),  # 24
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
