"""Zoom lens, 7 elements, 5.56 to 21 mm, f/2.99 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (20.51, 4.11, 4.77, 0.50298),
    2: (3.27, 19.64, 4.06, 0.505036),
    3: (1.96, 24.27, 3.62, 0.484149),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.62555, 0.000993078, 2.60059e-07, -7.38079e-08, 2.96694e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (42.286, 1.55, 1.68343),  # 1
        (5.125, 3.01, None),
        (8.875, 1.65, 1.84666),
        (13.534, d4, None),
        (0.0, 0.7, None),  # 5
        (20.648, 1.45, 1.696797),
        (-32.144, 0.1, None),
        (6.676, 3.6, 1.603112),
        (-9.67, 0.7, 1.8061),
        (6.052, 1.61, None),  # 10
        (-60.08, 1.25, 1.804),
        (-12.288, d12, None),
        (20.874, 2.25, 1.48749),
        (-35.146, d14, None),
        (0.0, 0.81, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
