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
    1: (0.17, 7.05, 4.03, 0.4695565),
    2: (5.4, 1.81, 3.03, 1.471088),
    3: (6.88, 0.33, 4.07, 0.4474246),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (22.7903, -0.00562838, -0.000118773, -1.36886e-05),
    19: (0.741373, -0.00361778, 1.31439e-05, -1.23548e-05),
}  # fmt: skip


def rows(d5, d13, d18, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (13.746, 0.3, 1.84666),  # 1
        (7.19, 1.01, 1.603112),
        (-111.074, 0.04, None),
        (6.652, 0.58, 1.696797),
        (17.839, d5, None),  # 5
        (8.785, 0.16, 1.834807),
        (1.517, 0.64, None),
        (-6.121, 0.14, 1.882997),
        (8.341, 0.11, None),
        (3.088, 0.55, 1.84666),  # 10
        (-7.139, 0.05, None),
        (-4.657, 0.14, 1.772499),
        (12.972, d13, None),
        (0.0, 0.65, None),
        (-3.626, 0.18, 1.772499),  # 15
        (-14.465, 0.37, None),
        (12.097, 0.81, 1.583126),
        (-3.671, d18, None),
        (4.97, 0.64, 1.583126),
        (-50.896, 0.3, None),  # 20
        (10.878, 0.18, 1.84666),
        (3.86, 0.8, 1.48749),
        (-5.57, 0.35, None),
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
