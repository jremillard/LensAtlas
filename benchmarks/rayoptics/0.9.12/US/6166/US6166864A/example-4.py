"""Zoom lens, 11 elements, 1 to 20.09 mm, f/1.45 to 3.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d17, d20, d22
    1: (0.13, 5.68, 2.75, 1.22, 0.820822),
    2: (4.33, 1.48, 1.46, 2.51, 0.8298898),
    3: (5.52, 0.29, 3.58, 0.39, 0.8129649),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0226914, -0.00038562, 0.000131875, 5.87667e-05, -0.000729183, 0.0),
    15: (-0.890748, -0.00394769, 0.000425368, -0.000177499, 3.13494e-05, 0.0),
    20: (-12.2783, -0.00203783, 0.00276322, -0.00399845, 0.00324721, -0.00141807),
}  # fmt: skip


def rows(d5, d13, d17, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (11.602, 0.3, 1.84666),  # 1
        (5.983, 1.13, 1.603112),
        (-65.031, 0.05, None),
        (5.35, 0.63, 1.696797),
        (13.654, d5, None),  # 5
        (9.563, 0.2, 1.834807),
        (1.419, 0.57, None),
        (-7.401, 0.17, 1.834),
        (3.555, 0.12, None),
        (2.506, 0.66, 1.84666),  # 10
        (-4.17, 0.05, None),
        (-3.062, 0.17, 1.882997),
        (12.531, d13, None),
        (0.0, 0.24, None),
        (4.296, 0.83, 1.583126),  # 15
        (-4.552, 0.17, 1.84666),
        (-6.489, d17, None),
        (3.016, 0.17, 1.805181),
        (1.615, 0.83, 1.583126),
        (-7.51, d20, None),  # 20
        (0.0, 0.8, 1.51633),
        (0.0, d22, None),  # 22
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
