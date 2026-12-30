"""Zoom lens, 10 elements, 36.505 to 102.032 mm, f/2.94 to 5.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d18
    1: (29.189, 7.282861),
    2: (11.825, 17.32634),
    3: (0.719, 35.28122),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.035077, -5.228067e-07, -3.877944e-09, 1.16951e-10, 1.640908e-14),
    16: (-0.300459, 5.721353e-06, 7.199471e-08, 6.221942e-10, -4.087988e-12),
}  # fmt: skip


def rows(d4, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-104.634, 0.901, 1.883),  # 1
        (30.331, 1.302, None),
        (32.705, 4.127, 1.84666),
        (155.989, d4, None),
        (21.215, 6.017, 1.61765),  # 5
        (-24.053, 1.45, 1.834),
        (-105.946, 0.855, None),
        (0.0, 0.868, None),
        (22.286, 3.794, 1.497),
        (-73.311, 2.077, None),  # 10
        (-45.16, 2.481, 1.90315),
        (15.975, 0.488, None),
        (17.177, 6.581, 1.62004),
        (-12.539, 0.859, 1.7725),
        (-31.745, 20.308, None),  # 15
        (-10.904, 0.824, 1.497),
        (-73.312, 2.064, 1.84666),
        (-38.005, d18, None),  # 18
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
