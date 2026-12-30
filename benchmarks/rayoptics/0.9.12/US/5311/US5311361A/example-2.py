"""Zoom lens, 10 elements, 36.29 to 68.12 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d20
    1: (1.8, 17.05, 22.55347),
    2: (7.28, 9.18, 25.13998),
    3: (15.51, 1.2, 24.829687),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -1.5935e-05, -2.8987e-07, 6.1279e-09),
}  # fmt: skip


def rows(d5, d11, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (33.028, 1.5, 1.80518),  # 1
        (22.948, 6.26, 1.56384),
        (57.153, 0.15, None),
        (26.911, 3.12, 1.5725),
        (47.73, d5, None),  # 5
        (237.019, 1.22, 1.72916),
        (15.837, 2.57, None),
        (36.328, 1.04, 1.7725),
        (17.272, 2.01, None),
        (17.276, 3.04, 1.71736),  # 10
        (40.541, d11, None),
        (0.0, 1.0, None),
        (11.132, 4.22, 1.51633),
        (-17.786, 0.45, None),
        (-14.786, 1.0, 1.78472),  # 15
        (-31.111, 5.96, None),
        (-78.894, 1.86, 1.54814),
        (-21.667, 4.03, None),
        (-7.697, 1.17, 1.7725),
        (-16.218, d20, None),  # 20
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
