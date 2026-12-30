"""Zoom lens, 9 elements, 36 to 68 mm, f/4.41 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d18
    1: (11.429, 23.410002),
    2: (5.97, 32.185736),
    3: (2.01, 44.210366),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, 3.3367e-05, 6.737e-08, -1.2555e-09, -5.7413e-12),
}  # fmt: skip


def rows(d6, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-4088.544, 1.54, 1.7725),  # 1
        (18.404, 3.01, None),
        (43.795, 1.5, 1.72916),
        (25.348, 1.6, None),
        (21.992, 2.5, 1.80518),  # 5
        (53.276, d6, None),
        (18.995, 4.74, 1.51633),
        (-19.372, 1.5, 1.80518),
        (-68.249, 0.7, None),
        (0.0, 0.7, None),  # 10
        (14.283, 3.96, 1.5231),
        (-37.333, 0.86, None),
        (-32.023, 2.49, 1.834),
        (26.263, 2.67, None),
        (26.479, 3.03, 1.60342),  # 15
        (-34.097, 8.1, None),
        (-9.377, 1.56, 1.72916),
        (-23.808, d18, None),  # 18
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
