"""Zoom lens, 7 elements, 35 to 90 mm, f/3.74 to 7.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d12, d14
    1: (2.9, 16.283, 7.444957),
    2: (9.959, 9.235, 23.00541),
    3: (15.281, 3.916, 48.04089),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 8.3865e-05, -1.2016e-08, 3.0902e-08, -9.5688e-10),
    13: (0.0, 5.2462e-05, 2.947e-07, -1.6378e-09, 5.539e-12),
}  # fmt: skip


def rows(d3, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (14.0136, 0.999, 1.6398),  # 1
        (10.6689, 2.9151, 1.48749),
        (24.7274, d3, None),
        (0.0, 0.9995, None),
        (-12.6296, 1.0193, 1.79952),  # 5
        (-27.9727, 0.7826, None),
        (12.1977, 1.4125, 1.7495),
        (11.6861, 0.8005, None),
        (37.2819, 2.5457, 1.56384),
        (-18.7435, 0.3053, None),  # 10
        (-24.7473, 1.5087, 1.65844),
        (-15.3555, d12, None),
        (-15.7248, 1.7985, 1.51633),
        (84.6331, d14, None),  # 14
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
