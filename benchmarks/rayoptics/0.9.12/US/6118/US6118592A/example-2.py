"""Zoom lens, 11 elements, 5.1 to 49 mm, f/3 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d11, d12, d18, d22
    1: (0.5, 4.405, 4.157, 1.253, 4.187455),
    2: (9.373, 3.462, 0.27, 1.096, 9.031863),
    3: (17.673, 0.405, 0.27, 0.25, 10.637954),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.000441, -0.00014918, -1.1725e-05, 0.0),
    11: (0.0, -0.0005958, -6.7687e-05, -1.8862e-05, 0.0),
    13: (0.0, -0.0026134, -2.7543e-05, 2.1388e-06, -1.8519e-08),
    19: (0.0, 0.0036437, 0.00021687, -2.6846e-05, 0.0),
    20: (0.0, 0.0038588, 0.00041681, -3.5432e-05, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (26.066, 0.5, 1.84666),  # 1
        (17.952, 2.463, 1.48749),
        (-195.422, 0.303, None),
        (18.774, 1.359, 1.618),
        (44.271, d5, None),  # 5
        (10.43, 0.45, 1.6968),
        (3.979, 3.032, None),
        (-7.126, 0.45, 1.6968),
        (7.367, 0.116, None),
        (7.145, 0.79, 1.84666),  # 10
        (58.141, d11, None),
        (0.0, d12, None),
        (7.538, 1.794, 1.54681),
        (-8.295, 0.085, None),
        (14.723, 0.4, 1.84666),  # 15
        (5.62, 0.191, None),
        (5.326, 1.964, 1.48749),
        (-7.077, d18, None),
        (11.982, 0.45, 1.7725),
        (4.112, 3.875, None),  # 20
        (5.667, 1.143, 1.50553),
        (9.421, d22, None),  # 22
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
