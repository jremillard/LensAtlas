"""Zoom lens, 7 elements, 4.7 to 13 mm, f/2.8 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.24  # no value depends on it

POSITIONS = {  # d3, d9, d11, d15
    1: (6.04, 1.34, 1.76, 0.689365),
    2: (3.32, 1.32, 4.49, 0.683762),
    3: (0.55, 2.66, 5.93, 0.667771),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.576, -0.000663222, 5.19142e-05, 3.41858e-06),
    3: (-31.443, -0.000424448, -2.32455e-07, 1.82275e-05),
    5: (32.85, -0.00219377, -7.72833e-05, 7.53132e-06),
    7: (-1.055, 0.00733888, 0.000441996, -1.81717e-05),
    9: (-10.179, 0.0450999, -0.00461578, 0.00184744),
    11: (-24.461, 0.0124411, -0.00206313, 0.000194143),
    13: (-11.947, -0.00412632, 0.000243311, -7.32948e-06),
}  # fmt: skip


def rows(d3, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-8.395, 0.6, 1.6779),  # 1
        (4.439, 0.98, 1.68893),
        (21.458, d3, None),
        (0.0, 0.08, None),
        (13.194, 0.65, 1.497),  # 5
        (-10.912, 0.19, None),
        (2.999, 1.34, 1.7432),
        (-5.935, 0.6, 1.68893),
        (3.541, d9, None),
        (-54.527, 0.6, 1.68893),  # 10
        (6.26, d11, None),
        (30.988, 1.48, 1.68893),
        (-5.446, 1.0, None),
        (0.0, 0.5, 1.51633),
        (0.0, d15, None),  # 15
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
