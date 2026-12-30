"""Zoom lens, 13 elements, 7.51 to 12.5 mm, f/2.62 to 3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d11, d12, d18, d21
    1: (1.4, 11.19, 5.805, 4.935, 6.31176),
    2: (6.44, 6.15, 3.348, 7.392, 6.263492),
    3: (11.48, 1.11, 1.644, 9.096, 6.169609),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.00015274, -1.32245e-06, 1.09498e-08, -4.24043e-11),
    13: (-6.26756, 0.000183557, -1.9103e-06, -5.84921e-08, 1.97434e-09),
    21: (3.66661, 0.000165329, -2.65988e-06, 8.32392e-08, -1.47477e-09),
}  # fmt: skip


def rows(d5, d11, d12, d18, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (29.916, 1.4, 1.84666),  # 1
        (20.987, 3.48, 1.60311),
        (63.867, 0.1, None),
        (18.034, 2.73, 1.60311),
        (42.342, d5, None),  # 5
        (1000.0, 0.04, 1.50703),
        (90.347, 0.96, 1.835),
        (6.327, 2.96, None),
        (-20.914, 1.04, 1.62299),
        (7.694, 5.57, 1.834),  # 10
        (-36.134, d11, None),
        (0.0, d12, None),
        (12.996, 0.04, 1.50703),
        (14.036, 3.45, 1.58913),
        (-21.51, 0.1, None),  # 15
        (11.861, 3.27, 1.7725),
        (-31.3, 0.81, 1.76182),
        (7.074, d18, None),
        (13.968, 3.23, 1.5168),
        (-39.144, 0.04, 1.50703),  # 20
        (-32.145, d21, None),  # 21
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
