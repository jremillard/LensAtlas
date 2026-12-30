"""Zoom lens, 19 elements, 9 to 13.5 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 0.45  # no value depends on it

POSITIONS = {  # d14, d19, d22
    1: (15.27, 1.14, 5.2),
    2: (8.79, 8.83, 4.0),
    3: (5.86, 14.09, 1.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.16496e-05, -1.37512e-08, 1.55219e-11, -9.48947e-15, 2.72161e-18),
    5: (0.0, 1.23089e-06, 1.58453e-07, -2.93819e-10, -9.70645e-13, 3.1498e-15),
    6: (0.0, 3.33504e-05, 6.65742e-08, 1.30829e-09, -7.64884e-12, 1.582e-14),
    18: (0.0, -1.12452e-05, 1.46196e-07, -2.42732e-10, 6.73558e-12, -1.33966e-14),
    19: (0.0, 8.37535e-06, 1.64809e-07, -7.11266e-12, 4.39885e-12, 5.3461e-15),
}  # fmt: skip


def rows(d14, d19, d22):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (166.07091, 3.5, 1.772499),  # 1
        (25.00244, 15.65668, None),
        (58.38991, 2.0, 1.696797),
        (20.01482, 10.42841, None),
        (296.67411, 1.4, 1.583126),  # 5
        (30.61118, 7.08107, None),
        (-54.28971, 1.2, 1.43875),
        (45.45125, 0.19986, None),
        (28.65621, 3.38892, 1.84666),
        (55.33305, 1.98071, None),  # 10
        (52.98182, 5.2711, 1.51633),
        (-42.82707, 0.19776, None),
        (-183.85075, 1.2, 1.834),
        (55.32533, d14, None),
        (24.018, 9.15521, 1.51633),  # 15
        (-25.10305, 1.2, 1.805181),
        (-47.75887, 0.2, None),
        (368.86885, 3.59632, 1.583126),
        (-45.70235, d19, None),
        (-66.25563, 1.0, 1.882997),  # 20
        (13.6311, 4.03194, 1.85478),
        (173.27617, d22, None),
        (0.0, 1.49724, None),
        (53.54771, 3.97931, 1.58913),
        (-20.71801, 1.0, 1.91082),  # 25
        (30.77153, 0.2, None),
        (20.36752, 4.18435, 1.805181),
        (-57.21607, 0.2, None),
        (-464.62521, 1.0, 1.800999),
        (13.27762, 5.0522, 1.496999),  # 30
        (-35.86192, 1.2571, None),
        (-162.01537, 5.13891, 1.48749),
        (-12.06668, 1.0, 1.85478),
        (-18.023, 37.98, None),  # 34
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
