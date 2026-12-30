"""Zoom lens, 10 elements, 6.5 to 62.6 mm, f/2.8 to 3.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18
    1: (0.3, 25.3, 6.3, 6.1),
    2: (12.4, 9.3, 7.2, 9.1),
    3: (21.0, 1.5, 16.3, 3.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-1.198, -2.67e-05, -7.61e-07, 2.49e-08, 0.0),
    17: (0.0, -0.00023, 1.15e-05, -2.78e-07, -1.12e-09),
    18: (76.283, -0.000219, 1.16e-05, -2.89e-07, 0.0),
}  # fmt: skip


def rows(d5, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (36.01, 1.2, 1.84666),  # 1
        (24.94, 4.8, 1.497),
        (388.81, 0.1, None),
        (26.05, 3.1, 1.6228),
        (92.1, d5, None),  # 5
        (53.55, 1.0, 1.834),
        (7.8, 4.9, None),
        (-26.05, 0.9, 1.51823),
        (10.22, 2.7, 1.92286),
        (32.66, d10, None),  # 10
        (0.0, 0.8, None),
        (12.32, 2.0, 1.58313),
        (-31.63, 0.4, None),
        (5.36, 2.2, 1.497),
        (19.56, 0.9, 1.72825),  # 15
        (4.38, d16, None),
        (13.15, 2.6, 1.58313),
        (-57.84, d18, None),
        (0.0, 0.9, 1.54771),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 0.6, None),  # 22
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
