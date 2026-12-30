"""Zoom lens, 11 elements, 1 to 20.01 mm, f/1.85 to 3.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d18, d21, d23
    1: (0.21, 5.68, 2.82, 0.73, 0.6966582),
    2: (4.35, 1.54, 1.12, 2.43, 0.6914961),
    3: (5.51, 0.37, 2.94, 0.61, 0.7035848),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-1.09373, -0.00256364, 0.00387936, -0.000739355, -0.00596622, 0.00358603),
    15: (-2.19525, 0.0243661, -0.00338432, -0.000729503, 0.00150629, -0.000262456),
    16: (-25.3128, 0.0046836, -0.00367596, 0.00250751, -4.68734e-06, -4.93152e-05),
}  # fmt: skip


def rows(d5, d13, d18, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (11.768, 0.32, 1.84666),  # 1
        (6.152, 1.28, 1.603112),
        (-36.138, 0.05, None),
        (5.155, 0.68, 1.638539),
        (12.283, d5, None),  # 5
        (11.941, 0.2, 1.834),
        (1.326, 0.58, None),
        (-2.951, 0.17, 1.804),
        (7.313, 0.15, None),
        (2.515, 0.59, 1.84666),  # 10
        (-5.746, 0.03, None),
        (-5.251, 0.17, 1.772499),
        (5.609, d13, None),
        (0.0, 0.24, None),
        (1.988, 0.88, 1.583126),  # 15
        (-6.724, 0.07, None),
        (3.021, 0.2, 1.805181),
        (1.756, d18, None),
        (2.963, 0.61, 1.51633),
        (-1.935, 0.17, 1.805181),  # 20
        (-4.0, d21, None),
        (0.0, 0.8, 1.51633),
        (0.0, d23, None),  # 23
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
