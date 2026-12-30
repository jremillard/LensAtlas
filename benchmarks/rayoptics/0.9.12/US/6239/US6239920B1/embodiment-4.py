"""Zoom lens, 9 elements, 4.4 to 12.6 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d19
    1: (0.744, 9.561, 5.387, 3.0, 3.611223),
    2: (6.119, 4.186, 3.034, 5.35, 3.61398),
    3: (8.642, 1.663, 1.442, 6.94, 3.615978),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -0.000162, -8.35e-07, 2.34e-07),
}  # fmt: skip


def rows(d6, d11, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (36.0, 1.1, 1.81263),  # 1
        (19.396, 0.72, None),
        (22.7, 4.81, 1.62555),
        (758.001, 0.2, None),
        (20.5, 3.13, 1.77621),  # 5
        (74.0, d6, None),
        (37.6, 0.78, 1.81081),
        (4.88, 2.67, None),
        (-7.26, 0.77, 1.6998),
        (10.25, 1.95, 1.85505),  # 10
        (-28.79, d11, None),
        (0.0, 1.68, None),
        (13.0, 2.32, 1.59142),
        (-22.444, d14, None),
        (14.86, 0.78, 1.85505),  # 15
        (4.9, 3.8, 1.66152),
        (-12.89, d17, None),
        (0.0, 4.0, 1.51872),
        (0.0, d19, None),  # 19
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
