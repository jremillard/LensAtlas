"""Zoom projection lens, 15 elements, 15.88 to 30.68 mm, f/2.29 to 3.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 0.79  # no value depends on it

POSITIONS = {  # d2, d11, d15, d26, d30
    1: (1.36, 4.33, 25.85, 34.0, 0.4927498),
    2: (6.65, 3.78, 11.68, 43.43, 0.4740715),
    3: (4.1, 3.34, 0.79, 57.3, 0.4535939),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.947933, 3.50617e-05, -1.07994e-07, 1.0474e-09, -5.70307e-12, 1.51835e-14),
    20: (2.99018, -4.12848e-05, -1.59851e-08, 1.61039e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d15, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (119.437, 2.2, 1.5168),  # 1
        (0.0, d2, None),
        (83.959, 2.0, 1.8061),
        (14.236, 5.58, None),
        (-32.917, 1.5, 1.694),  # 5
        (84.68, 0.7, None),
        (0.0, 5.41, 1.59551),
        (-12.904, 1.5, 1.834),
        (-62.022, 0.2, None),
        (507.965, 2.74, 1.84666),  # 10
        (-36.035, d11, None),
        (-16.463, 1.4, 1.72825),
        (-24.983, 0.2, None),
        (-5436.229, 1.94, 1.8061),
        (-74.19, d15, None),  # 15
        (24.23, 5.21, 1.497),
        (-163.779, 0.2, None),
        (37.82, 2.95, 1.48749),
        (285.179, 8.4, None),
        (-66.342, 2.0, 1.7433),  # 20
        (74.637, 2.83, None),
        (-93.901, 1.4, 1.8061),
        (28.321, 4.93, 1.48749),
        (-32.593, 0.61, None),
        (-283.159, 4.81, 1.497),  # 25
        (-20.72, d26, None),
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.66, None),
        (0.0, 3.0, 1.48745),
        (0.0, d30, None),  # 30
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
