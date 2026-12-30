"""Zoom lens, 12 elements, 1 to 16.18 mm, f/1.65 to 2.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d18, d23, d29
    1: (0.17, 8.24, 4.45, 0.71, 0.2629082),
    2: (6.84, 1.56, 3.58, 1.58, 0.2661123),
    3: (8.11, 0.29, 4.5, 0.66, 0.2655288),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-0.321676, -0.00502199, 0.000343423, -5.34423e-05, 6.63471e-06),
    19: (8.20606, -0.00323828, -0.000313477, 1.5891e-05, -1.56447e-05),
}  # fmt: skip


def rows(d5, d13, d18, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (14.267, 0.32, 1.84666),  # 1
        (7.836, 0.99, 1.603112),
        (-531.339, 0.04, None),
        (7.642, 0.6, 1.696797),
        (20.339, d5, None),  # 5
        (10.272, 0.16, 1.882997),
        (1.653, 0.51, None),
        (35.74, 0.16, 1.696797),
        (6.961, 0.3, None),
        (-3.392, 0.16, 1.696797),  # 10
        (32.469, 0.09, None),
        (5.32, 0.41, 1.84666),
        (-9.741, d13, None),
        (0.0, 0.64, None),
        (-4.155, 0.18, 1.622992),  # 15
        (11.372, 0.18, None),
        (6.638, 0.85, 1.583126),
        (-3.736, d18, None),
        (7.166, 0.51, 1.583126),
        (-23.566, 0.03, None),  # 20
        (5.042, 0.18, 1.84666),
        (2.805, 0.96, 1.48749),
        (-9.802, d23, None),
        (0.0, 0.35, 1.51633),
        (0.0, 0.71, None),  # 25
        (0.0, 0.24, 1.55),
        (0.0, 3.54, 1.58913),
        (0.0, 0.43, 1.52),
        (0.0, d29, None),  # 29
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
