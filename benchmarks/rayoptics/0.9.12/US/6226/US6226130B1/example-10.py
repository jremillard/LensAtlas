"""Zoom lens, 14 elements, 1 to 15.41 mm, f/1.65 to 2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d21, d34
    1: (0.17, 6.89, 3.53, 0.2656267),
    2: (5.71, 1.35, 2.55, 1.247707),
    3: (6.76, 0.3, 3.5, 0.311793),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.2178, -0.002194, -0.0002367, 4.52e-05, -8.647e-06),
    26: (-4.68, -0.005845, 0.001788, -0.0002926, 3.446e-05),
}  # fmt: skip


def rows(d5, d13, d21, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (14.679, 0.3, 1.84666),  # 1
        (7.315, 0.94, 1.603112),
        (-59.942, 0.04, None),
        (6.825, 0.58, 1.696797),
        (20.017, d5, None),  # 5
        (14.839, 0.16, 1.882997),
        (1.57, 0.56, None),
        (-5.096, 0.14, 1.882997),
        (7.898, 0.11, None),
        (3.394, 0.55, 1.84666),  # 10
        (-5.13, 0.02, None),
        (-4.356, 0.14, 1.772499),
        (51.492, d13, None),
        (0.0, 0.45, None),
        (-14.996, 0.18, 1.804),  # 15
        (4.405, 0.3, None),
        (-13.173, 0.35, 1.60342),
        (-6.245, 0.03, None),
        (4.034, 1.08, 1.583126),
        (-3.337, 0.18, 1.696797),  # 20
        (-5.032, d21, None),
        (3.666, 0.71, 1.48749),
        (-51.198, 0.09, None),
        (-9.824, 0.18, 1.84666),
        (13.203, 0.62, 1.48749),  # 25
        (-3.269, 0.35, None),
        (0.0, 0.35, 1.51633),
        (0.0, 0.71, None),
        (0.0, 0.14, 1.55),
        (0.0, 0.28, 1.52),  # 30
        (0.0, 3.54, 1.58913),
        (0.0, 0.1, 1.55),
        (0.0, 0.14, 1.51633),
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
