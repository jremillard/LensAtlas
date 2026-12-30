"""Zoom lens, 10 elements, 1 to 12.09 mm, f/1.85 to 2.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d14, d17, d23
    1: (0.34, 5.47, 1.64, 0.777624),
    2: (4.36, 1.45, 0.39, 2.03256),
    3: (5.49, 0.31, 1.07, 1.367563),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-1.886, -0.0001887, -0.0001544, -0.0001929, 3.988e-05),
    21: (-4.76, -0.01017, -0.002201, -0.002286, 0.0004801),
}  # fmt: skip


def rows(d8, d14, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (24.714, 0.64, 1.84666),  # 1
        (8.471, 1.2, None),
        (9.116, 2.0, 1.51633),
        (-98.727, 0.06, None),
        (11.897, 1.03, 1.603112),  # 5
        (110.967, 0.06, None),
        (6.887, 0.91, 1.772499),
        (16.247, d8, None),
        (21.688, 0.18, 1.882997),
        (1.847, 0.85, None),  # 10
        (-2.83, 0.18, 1.696797),
        (3.062, 0.27, None),
        (3.822, 0.48, 1.84666),
        (-30.395, d14, None),
        (0.0, 0.33, None),  # 15
        (3.223, 0.67, 1.583126),
        (-11.919, d17, None),
        (3.737, 0.21, 1.84666),
        (1.583, 0.04, None),
        (1.722, 0.94, 1.583126),  # 20
        (-4.363, 1.21, None),
        (0.0, 1.17, 1.51633),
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
