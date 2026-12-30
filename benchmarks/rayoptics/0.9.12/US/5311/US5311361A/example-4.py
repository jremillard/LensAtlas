"""Zoom lens, 9 elements, 36.22 to 67.98 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d18
    1: (1.88, 16.73, 21.398633),
    2: (7.06, 8.95, 24.187387),
    3: (12.4, 1.2, 26.568305),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -2.0475e-05, -1.7753e-07, 5.8664e-09),
    17: (0.0, -3.8642e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (48.641, 1.5, 1.80518),  # 1
        (27.491, 6.34, 1.56883),
        (121.681, 0.15, None),
        (23.394, 3.59, 1.53996),
        (43.247, d5, None),  # 5
        (480.607, 1.2, 1.72916),
        (19.456, 1.68, None),
        (37.242, 1.04, 1.7725),
        (15.902, 2.7, None),
        (18.063, 2.61, 1.76182),  # 10
        (35.918, d11, None),
        (0.0, 1.0, None),
        (10.979, 7.52, 1.51633),
        (-14.332, 0.2, None),
        (-12.439, 1.0, 1.7847),  # 15
        (-23.18, 10.2, None),
        (-7.236, 1.17, 1.7725),
        (-11.779, d18, None),  # 18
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
