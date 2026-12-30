"""Zoom lens, 8 elements, 6.88 to 46.29 mm, f/3.3 to 5.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.34  # no value depends on it

POSITIONS = {  # d3, d7, d15, d17
    1: (0.68, 12.42, 2.28, 5.03),
    2: (7.52, 6.96, 8.77, 3.69),
    3: (13.7, 0.69, 14.93, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.92559e-05, -6.29929e-08, 2.03948e-10, 0.0),
    4: (0.089, 0.000203912, 1.0118e-05, -1.28824e-07, 0.0),
    5: (-0.406, -0.00038031, 1.04953e-05, 2.2914e-07, 0.0),
    10: (-0.227, -0.00105417, -2.31881e-05, 0.0, 0.0),
    11: (0.0, 0.000650102, -2.65162e-05, 1.92181e-06, 0.0),
    16: (0.0, 0.000147469, -1.30252e-06, 6.46852e-07, -2e-08),
}  # fmt: skip


def rows(d3, d7, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (22.538, 0.8, 2.0017),  # 1
        (18.176, 4.07, 1.497),
        (-27.449, d3, None),
        (-11.281, 0.9, 1.8061),
        (6.54, 0.99, None),  # 5
        (10.399, 1.88, 2.10227),
        (22.503, d7, None),
        (0.0, 0.98, None),
        (0.0, -0.1, None),
        (4.505, 3.06, 1.497),  # 10
        (-11.895, 0.22, None),
        (5.146, 1.18, 1.60342),
        (7.646, 0.39, 2.0033),
        (3.245, 0.7, None),
        (0.0, d15, None),  # 15
        (24.762, 2.06, 1.7433),
        (-66.758, d17, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.37, None),  # 21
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
