"""Zoom lens, 15 elements, 20.2 to 140.4 mm, f/4.65 to 5.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d26, d34
    1: (1.5, 15.741, 6.55, 1.731, 2.636196),
    2: (18.054, 7.622, 3.307, 20.594, 2.635079),
    3: (32.384, 1.5, 0.7, 35.822, 2.644907),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -2.9128e-07, -5.3706e-08, 7.132e-10, -3.7618e-12, 5.7958e-15),
    23: (0.0, 1.9235e-05, -4.3123e-07, 6.6528e-09, -1.1019e-10, -3.5292e-13),
    24: (0.0, 0.00011942, -1.1184e-07, 4.4019e-09, -3.1761e-11, -7.7476e-13),
    30: (0.0, -4.1378e-07, 1.0694e-08, -2.3259e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d20, d26, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (92.166, 1.4, 1.8335),  # 1
        (56.497, 6.15, 1.4931),
        (-319.06, 0.1, None),
        (39.303, 4.65, 1.60311),
        (109.947, d5, None),  # 5
        (109.947, 1.3, 1.76683),
        (14.774, 4.5, None),
        (-32.796, 0.9, 1.7545),
        (28.512, 0.08, None),
        (23.14, 2.95, 1.8335),  # 10
        (-104.975, 0.6, None),
        (-62.052, 0.8, 1.6968),
        (51.335, d13, None),
        (0.0, 0.5, None),
        (18.507, 3.85, 1.51742),  # 15
        (-56.171, 0.08, None),
        (18.468, 3.25, 1.48749),
        (-360.023, 1.65, None),
        (-26.148, 0.9, 1.84666),
        (58.214, d20, None),  # 20
        (16.626, 4.55, 1.51742),
        (-24.842, 3.35, None),
        (-19.913, 1.3, 1.76683),
        (1607.252, 0.95, None),
        (222.986, 1.25, 1.67339),  # 25
        (-85.731, d26, None),
        (32.298, 4.194, 1.62346),
        (1607.174, 2.54, None),
        (171.729, 1.1, 1.84666),
        (31.216, 2.5, None),  # 30
        (0.0, 3.2, 1.5168),
        (0.0, 0.5, None),
        (0.0, 13.8, 1.5168),
        (0.0, d34, None),  # 34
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
