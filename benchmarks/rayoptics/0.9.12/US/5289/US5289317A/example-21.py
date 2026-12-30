"""Zoom lens, 8 elements, 28.8 to 68 mm, f/3.6 to 7.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (9.2, 8.74, 10.87747),
    2: (3.04, 3.78, 29.62767),
    3: (1.0, 2.5, 40.64265),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -1.57e-05, -9.48e-08, 4.49e-11, -1.76e-11),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-31.09, 1.3, 1.7725),  # 1
        (18.55, 1.08, None),
        (20.14, 4.37, 1.68893),
        (-1228.32, d4, None),
        (27.39, 3.83, 1.51633),  # 5
        (-33.6, 0.15, None),
        (13.62, 3.16, 1.53996),
        (224.04, 0.55, None),
        (-48.09, 3.25, 1.84666),
        (14.75, 0.42, None),  # 10
        (22.94, 2.55, 1.66693),
        (-33.04, 1.0, None),
        (0.0, d13, None),
        (99.1, 4.16, 1.585),
        (-21.16, 2.92, None),  # 15
        (-12.25, 1.3, 1.7725),
        (109.04, d17, None),  # 17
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
