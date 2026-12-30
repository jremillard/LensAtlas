"""Zoom lens, 7 elements, 5.4 to 10.5 mm, f/2.75 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d13, d17
    1: (10.224, 1.0, 2.015861),
    2: (5.176, 3.307, 2.029939),
    3: (1.5, 6.708, 1.983848),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00015951, 1.4779e-07, 5.6026e-08),
    14: (0.0, -0.00027776, 2.3365e-06, 1.9731e-07),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (14.652, 1.2, 1.5834),  # 1
        (8.289, 1.623, None),
        (26.068, 0.9, 1.79271),
        (5.496, 1.179, None),
        (7.356, 1.921, 1.84666),  # 5
        (15.373, d6, None),
        (0.0, 1.5, None),
        (7.124, 3.411, 1.85),
        (-11.538, 0.154, None),
        (-8.339, 1.713, 1.72418),  # 10
        (5.686, 0.401, None),
        (10.731, 2.078, 1.7545),
        (-18.326, d13, None),
        (8.148, 3.002, 1.5251),
        (16.995, 0.795, None),  # 15
        (0.0, 3.4, 1.54426),
        (0.0, d17, None),  # 17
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
