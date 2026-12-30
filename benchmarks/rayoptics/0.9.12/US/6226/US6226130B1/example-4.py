"""Zoom lens, 12 elements, 1 to 16.1 mm, f/1.65 to 2.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d18, d29
    1: (0.16, 7.01, 4.16, 0.434547),
    2: (5.37, 1.81, 3.15, 1.436091),
    3: (6.84, 0.34, 4.19, 0.398765),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (25.6943, -0.00608402, -0.000111466, -2.83007e-05),
    19: (0.627497, -0.00350832, 4.82436e-05, -1.48759e-05),
}  # fmt: skip


def rows(d5, d13, d18, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (14.266, 0.3, 1.84666),  # 1
        (7.309, 1.01, 1.603112),
        (-76.889, 0.04, None),
        (6.599, 0.58, 1.696797),
        (17.367, d5, None),  # 5
        (8.25, 0.16, 1.882997),
        (1.567, 0.67, None),
        (-6.044, 0.14, 1.882997),
        (9.892, 0.11, None),
        (3.116, 0.55, 1.84666),  # 10
        (-5.918, 0.05, None),
        (-4.064, 0.14, 1.772499),
        (10.682, d13, None),
        (0.0, 0.66, None),
        (-3.562, 0.18, 1.772499),  # 15
        (-16.115, 0.32, None),
        (12.11, 0.81, 1.603112),
        (-3.604, d18, None),
        (5.099, 0.66, 1.583126),
        (-27.004, 0.3, None),  # 20
        (12.568, 0.18, 1.84666),
        (4.078, 0.78, 1.48749),
        (-5.659, 0.35, None),
        (0.0, 0.35, 1.51633),
        (0.0, 0.71, None),  # 25
        (0.0, 0.24, 1.55),
        (0.0, 3.54, 1.58913),
        (0.0, 0.42, 1.52),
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
