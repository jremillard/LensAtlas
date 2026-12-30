"""Zoom lens, 12 elements, 1 to 16.19 mm, f/1.65 to 2.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d18, d23, d29
    1: (0.17, 7.88, 4.34, 0.71, 0.2767397),
    2: (6.54, 1.51, 3.39, 1.66, 0.2821439),
    3: (7.75, 0.3, 4.36, 0.68, 0.2930139),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.590044, -0.00461834, 2.73104e-05, 1.83072e-05, -8.59214e-07),
    19: (9.96953, -0.00282918, -0.000147398, -4.21392e-06, -9.02354e-06),
}  # fmt: skip


def rows(d5, d13, d18, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (14.036, 0.3, 1.84666),  # 1
        (7.631, 0.97, 1.603112),
        (-155.73, 0.04, None),
        (7.103, 0.58, 1.696797),
        (17.488, d5, None),  # 5
        (13.561, 0.16, 1.882997),
        (1.601, 0.49, None),
        (-12.712, 0.16, 1.882997),
        (11.388, 0.22, None),
        (-3.652, 0.16, 1.696797),  # 10
        (-11014.139, 0.09, None),
        (5.63, 0.42, 1.84666),
        (-7.298, d13, None),
        (0.0, 0.59, None),
        (-5.232, 0.18, 1.696797),  # 15
        (15.564, 0.21, None),
        (6.357, 0.81, 1.583126),
        (-4.38, d18, None),
        (8.122, 0.51, 1.583126),
        (-21.255, 0.04, None),  # 20
        (4.496, 0.18, 1.84666),
        (2.655, 0.96, 1.48749),
        (-11.454, d23, None),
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
