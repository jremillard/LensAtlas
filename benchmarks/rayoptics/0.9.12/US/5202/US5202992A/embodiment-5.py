"""Zoom lens, 12 elements, 7.2 to 40.99 mm, f/1.64 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d10, d12, d17, d21
    1: (1.0, 16.4, 5.24, 4.67, 2.0),
    2: (11.2, 6.2, 4.45, 5.46, 1.99708),
    3: (15.4, 2.0, 8.42, 1.49, 1.996391),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.94404, -4.57908e-05, 8.90194e-08, -5.39124e-09, 1.23222e-10),
    18: (-31.1174, -7.81744e-05, 4.95831e-07, -2.91924e-08, 2.94816e-10),
}  # fmt: skip


def rows(d5, d10, d12, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (36.672, 0.8, 1.80518),  # 1
        (18.789, 3.8, 1.51633),
        (-52.851, 0.2, None),
        (14.502, 2.0, 1.62299),
        (23.419, d5, None),  # 5
        (18.367, 0.65, 1.7725),
        (7.407, 2.5, None),
        (-10.46, 0.6, 1.6968),
        (10.46, 1.7, 1.84666),
        (174.263, d10, None),  # 10
        (13.897, 1.8, 1.6968),
        (38.897, d12, None),
        (250.208, 1.8, 1.62299),
        (-19.212, 0.53, None),
        (19.084, 0.77, 1.84666),  # 15
        (7.895, 3.1, 1.6968),
        (-73.283, d17, None),
        (50.0, 1.8, 1.492),
        (41.439, 1.64, None),
        (0.0, 4.0, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
