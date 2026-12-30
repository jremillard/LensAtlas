"""Zoom lens, 10 elements, 39 to 175 mm, f/3.71 to 11.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d19
    1: (4.0, 18.56, 9.901379),
    2: (14.94, 7.8, 39.616742),
    3: (22.44, 1.0, 98.393376),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-3.6194, -8.6967e-06, 1.756e-06, -3.6618e-08, 1.1187e-10),
    12: (-0.1399, 3.8232e-05, 2.1833e-06, -4.719e-08, 2.4712e-10),
    16: (0.5256, 1.2519e-05, -1.5347e-07, 6.898e-10, 0.0),
    18: (-0.8268, -1.2225e-05, 2.9926e-07, -1.1295e-09, 0.0),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-35.051, 1.2, 1.834),  # 1
        (23.885, 0.1, None),
        (23.983, 4.05, 1.54814),
        (-34.189, 0.2, None),
        (30.343, 4.05, 1.51742),  # 5
        (-38.146, d6, None),
        (0.0, 1.5, None),
        (-18.069, 1.2, 1.7725),
        (16.571, 4.15, 1.72825),
        (-31.048, 0.2, None),  # 10
        (75.99, 4.16, 1.56384),
        (-26.235, 0.8, None),
        (-20.768, 1.2, 1.80518),
        (33.557, 3.98, 1.6968),
        (-14.794, d15, None),  # 15
        (-57.277, 3.85, 1.80518),
        (-23.333, 2.94, None),
        (-13.492, 1.85, 1.72916),
        (77.312, d19, None),  # 19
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
