"""Zoom lens, 10 elements, 1 to 16 mm, f/1.65 to 2.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d15, d20
    1: (0.22, 5.78, 2.46, 1.885391),
    2: (4.04, 1.96, 1.37, 2.978401),
    3: (5.12, 0.88, 2.68, 1.686255),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-2.428, 0.003873, 0.0002253, -2.804e-05, -2.798e-06),
    18: (6.725, 0.005997, 0.0008073, -0.0007072, 0.0003799),
}  # fmt: skip


def rows(d5, d11, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (11.172, 0.31, 1.84666),  # 1
        (5.738, 1.2, 1.603112),
        (-70.776, 0.05, None),
        (5.01, 0.73, 1.712995),
        (12.4, d5, None),  # 5
        (9.837, 0.14, 1.772499),
        (1.206, 0.61, None),
        (-2.849, 0.14, 1.696797),
        (3.164, 0.18, None),
        (2.963, 0.36, 1.84666),  # 10
        (123.034, d11, None),
        (0.0, 0.26, None),
        (4.976, 0.17, 1.834),
        (3.84, 1.07, 1.583126),
        (-9.115, d15, None),  # 15
        (3.596, 0.17, 1.84666),
        (1.899, 0.99, 1.603112),
        (-5.573, 0.71, None),
        (0.0, 1.03, 1.51633),
        (0.0, d20, None),  # 20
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
