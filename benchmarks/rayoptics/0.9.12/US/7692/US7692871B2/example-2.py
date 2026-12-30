"""Zoom lens, 13 elements, 5.2 to 102.24 mm, f/2.87 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d13, d21, d25, d27
    1: (0.8, 34.44, 7.73, 5.43, 3.637081),
    2: (31.09, 4.78, 11.11, 15.31, 3.646883),
    3: (39.49, 1.88, 38.63, 2.46, 3.635597),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0440217, -5.94488e-05, -5.65696e-07, 1.25757e-08, -4.84879e-10),
    23: (-0.478176, -5.01954e-06, 8.05793e-07, -3.14984e-08, 4.85734e-10),
}  # fmt: skip


def rows(d5, d13, d21, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (70.756, 1.9, 1.8061),  # 1
        (35.603, 5.88, 1.496999),
        (6219.853, 0.1, None),
        (34.737, 4.35, 1.603112),
        (141.972, d5, None),  # 5
        (50.161, 1.0, 1.882997),
        (8.871, 3.81, None),
        (63.421, 0.85, 1.882997),
        (16.76, 2.91, None),
        (-52.934, 0.75, 1.882997),  # 10
        (64.163, 0.1, None),
        (21.229, 2.3, 1.92286),
        (-443.451, d13, None),
        (0.0, 1.39, None),
        (10.252, 3.18, 1.743198),  # 15
        (36.275, 1.82, None),
        (18.242, 1.05, 1.8061),
        (9.667, 0.26, None),
        (14.736, 0.6, 2.0033),
        (6.874, 2.07, 1.693501),  # 20
        (-116.545, d21, None),
        (0.0, 0.0, None),
        (23.388, 2.52, 1.743198),
        (-30.811, 0.5, 1.717362),
        (110.106, d25, None),  # 25
        (0.0, 0.75, 1.51633),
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
