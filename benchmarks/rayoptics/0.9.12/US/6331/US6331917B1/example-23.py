"""Zoom lens, 9 elements, 2.976 to 8.549 mm, f/2.64 to 3.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.15  # no value depends on it

POSITIONS = {  # d2, d7, d8, d13, d17
    1: (0.45, 6.18, 3.61, 1.07, 2.909384),
    2: (3.82, 2.81, 2.46, 1.67, 3.461642),
    3: (5.95, 0.68, 0.59, 2.49, 4.521775),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, -0.00268388, 8.86517e-05, -6.80012e-05, 1.654e-05, -1.50666e-06),
}  # fmt: skip


def rows(d2, d7, d8, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (12.405, 1.98, 1.48749),  # 1
        (0.0, d2, None),
        (15.574, 0.45, 1.84666),
        (3.425, 1.88, None),
        (-11.707, 0.43, 1.48749),  # 5
        (4.402, 1.51, 1.84666),
        (34.871, d7, None),
        (0.0, d8, None),
        (4.077, 1.55, 1.58913),
        (-12.99, 0.09, None),  # 10
        (6.194, 1.4, 1.7725),
        (36.559, 0.41, 1.84666),
        (2.869, d13, None),
        (7.598, 1.14, 1.804),
        (-10.188, 0.41, None),  # 15
        (-6.224, 0.45, 1.84666),
        (-9.384, d17, None),  # 17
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
