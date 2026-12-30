"""Zoom lens, 12 elements, 28.85 to 101.49 mm, f/3.29 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d15, d21
    1: (7.3, 1.0, 10.18, 6.979768),
    2: (4.25, 5.83, 4.2, 25.449975),
    3: (0.29, 8.72, 0.79, 57.115598),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.297, -5.495e-06, -1.753e-08, 0.0),
    11: (5.794, -7.033e-05, -5.377e-07, -8.804e-09),
    15: (-2.657, -0.0001393, 1.88e-07, -2.909e-09),
}  # fmt: skip


def rows(d5, d9, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (163.89, 3.25, 1.51633),  # 1
        (-26.34, 1.2, 1.804),
        (16.98, 1.21, None),
        (18.93, 2.5, 1.84665),
        (108.28, d5, None),  # 5
        (16.38, 0.9, 1.84665),
        (11.85, 4.6, 1.48749),
        (-19.38, 0.9, 1.84665),
        (-25.91, d9, None),
        (0.0, 2.0, None),  # 10
        (-24.61, 2.07, 1.80518),
        (-71.21, 0.48, None),
        (-44.54, 1.3, 1.65159),
        (-317.49, 5.0, 1.77249),
        (-13.39, d15, None),  # 15
        (-33.6, 2.3, 1.84665),
        (-22.01, 0.77, None),
        (-25.47, 1.3, 1.69679),
        (-654.85, 4.11, None),
        (-18.51, 1.5, 1.77249),  # 20
        (-202.43, d21, None),  # 21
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
