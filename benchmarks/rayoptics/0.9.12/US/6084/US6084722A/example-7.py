"""Zoom lens, 11 elements, 1 to 15.67 mm, f/1.65 to 2.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d16, d21, d27
    1: (0.16, 6.89, 1.88, 0.71, 0.2257497),
    2: (5.7, 1.35, 0.96, 1.63, 0.2202986),
    3: (6.76, 0.29, 1.91, 0.68, 0.2024867),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (3.91048, -0.00420704, 0.000216379, -0.000172108, 2.12944e-05),
    21: (-18.2864, -0.00179172, 0.00121802, -0.000712457, 0.000133368),
}  # fmt: skip


def rows(d5, d13, d16, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (13.286, 0.3, 1.84666),  # 1
        (7.089, 0.99, 1.603112),
        (-64.08, 0.04, None),
        (5.945, 0.57, 1.696797),
        (12.402, d5, None),  # 5
        (8.319, 0.16, 1.882997),
        (1.448, 0.65, None),
        (-3.89, 0.14, 1.882997),
        (13.594, 0.11, None),
        (3.756, 0.58, 1.84666),  # 10
        (-5.75, 0.06, None),
        (-5.488, 0.14, 1.772499),
        (105.582, d13, None),
        (0.0, 3.44, None),
        (6.417, 0.62, 1.583126),  # 15
        (-188.712, d16, None),
        (13.312, 0.53, 1.48749),
        (-10.652, 0.03, None),
        (6.778, 0.18, 1.84666),
        (3.125, 0.92, 1.583126),  # 20
        (-11.096, d21, None),
        (0.0, 0.35, 1.51633),
        (0.0, 0.71, None),
        (0.0, 0.24, 1.55),
        (0.0, 3.54, 1.58913),  # 25
        (0.0, 0.43, 1.52),
        (0.0, d27, None),  # 27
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
